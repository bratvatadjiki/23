from fastapi import APIRouter

from app.api import admin, audit, auth, builder, health, jobs, links, notifications, psychologist, public, report_templates, reports, submissions, tests

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(admin.router)
api_router.include_router(psychologist.router)
api_router.include_router(tests.router)
api_router.include_router(links.router)
api_router.include_router(public.router)
api_router.include_router(submissions.router)
api_router.include_router(reports.router)
api_router.include_router(notifications.router)
api_router.include_router(builder.router)
api_router.include_router(audit.router)
api_router.include_router(report_templates.router)
api_router.include_router(jobs.router)
api_router.include_router(health.router)
