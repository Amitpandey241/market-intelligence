from apscheduler.schedulers.background import BackgroundScheduler
from app.pipeline import run_pipeline

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_pipeline, "interval", hours=1)
    scheduler.start()
