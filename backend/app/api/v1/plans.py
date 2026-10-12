import os
import datetime
from typing import Dict, Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.domain import Project, BIMElement, AuditLog
from app.services.pdf_plan_analyzer import analyze_construction_plan_pdf
from app.services.generate_sample_pdf import generate_sample_construction_plan_pdf, SAMPLE_PDF_PATH

router = APIRouter(tags=["Construction Plan PDF Intelligence"])


@router.post(
    "/projects/{project_id}/analyze-plan-pdf",
    status_code=status.HTTP_200_OK,
    summary="Analyze Construction Plan & Schedule PDF"
)
async def analyze_plan_pdf_endpoint(
    project_id: str,
    pdf_file: UploadFile = File(..., description="Construction plan / schedule PDF file"),
    db: Session = Depends(get_db)
):
    """
    Upload a construction plan PDF (e.g. Schedule Timeline, Gantt Milestone sheet,
    or 2D CAD Blueprint Specification).
    The system parses the document, extracts key timeline milestones, planned start
    and completion dates, detects structural BIM elements & spatial zones,
    and generates a high-resolution preview image.
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project '{project_id}' not found."
        )

    # Validate file format
    filename = pdf_file.filename or "construction_plan.pdf"
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file format. Please upload a valid PDF file (.pdf)."
        )

    pdf_bytes = await pdf_file.read()
    if len(pdf_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded PDF file is empty."
        )

    try:
        analysis_result = analyze_construction_plan_pdf(
            pdf_bytes=pdf_bytes,
            filename=filename,
            project_id=project_id,
            db=db
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Error parsing PDF document: {str(e)}"
        )

    return analysis_result


@router.post(
    "/projects/{project_id}/apply-pdf-schedule",
    status_code=status.HTTP_200_OK,
    summary="Apply Analyzed PDF Schedule to Active 4D Project"
)
async def apply_pdf_schedule_to_project(
    project_id: str,
    payload: Dict[str, Any],
    db: Session = Depends(get_db)
):
    """
    Applies the extracted schedule dates and milestones from the analyzed PDF directly
    to the active project database, updating planned milestone dates for 4D simulation.
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project '{project_id}' not found.")

    elements_data = payload.get("extracted_elements", [])
    updated_count = 0
    created_count = 0

    for item in elements_data:
        el_id = item.get("id")
        if not el_id:
            continue

        start_str = item.get("planned_start")
        end_str = item.get("planned_end") or item.get("planned_finish")
        if not start_str or not end_str:
            continue

        try:
            start_date = datetime.date.fromisoformat(start_str)
            end_date = datetime.date.fromisoformat(end_str)
        except ValueError:
            continue

        existing = db.query(BIMElement).filter(
            BIMElement.project_id == project_id,
            BIMElement.id == el_id
        ).first()

        label_val = item.get("label") or item.get("name") or f"Structural Member {el_id}"
        type_val = item.get("element_type") or item.get("category") or "Column"

        if existing:
            existing.planned_start = start_date
            existing.planned_end = end_date
            if item.get("spatial_zone"):
                existing.spatial_zone = item.get("spatial_zone")
            if label_val:
                existing.label = label_val
            updated_count += 1
        else:
            new_el = BIMElement(
                id=el_id,
                project_id=project_id,
                element_type=type_val,
                label=label_val,
                spatial_zone=item.get("spatial_zone", "General"),
                model_version_id="v1.0",
                planned_start=start_date,
                planned_end=end_date,
                verification_state="not_started",
                confidence=1.0
            )
            db.add(new_el)
            created_count += 1

    # Log audit trail
    now = datetime.datetime.now(datetime.timezone.utc)
    audit = AuditLog(
        id=f"aud-pdf-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}",
        project_id=project_id,
        action="UPDATE",
        entity_type="SCHEDULE_TIMELINE",
        entity_id="PDF_SCHEDULE",
        actor_id="eng_coordinator_01",
        details_json=f'{{"action":"APPLY_PDF_SCHEDULE","updated":{updated_count},"created":{created_count}}}',
        created_at=now
    )
    db.add(audit)
    db.commit()

    return {
        "status": "success",
        "project_id": project_id,
        "updated_elements_count": updated_count,
        "created_elements_count": created_count,
        "message": f"Successfully synced {updated_count + created_count} elements with 4D schedule."
    }


@router.get(
    "/sample-construction-plan-pdf",
    summary="Download Official Sample Construction Plan & Schedule PDF"
)
def get_sample_construction_plan_pdf():
    """Returns the pre-generated sample construction plan & schedule PDF."""
    if not os.path.exists(SAMPLE_PDF_PATH):
        generate_sample_construction_plan_pdf(SAMPLE_PDF_PATH)
    return FileResponse(
        SAMPLE_PDF_PATH,
        media_type="application/pdf",
        filename="Central_Terminal_Metro_Construction_Plan_Schedule.pdf"
    )
