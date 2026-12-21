from celery.result import AsyncResult

def report_status(request, task_id):
    task = AsyncResult(task_id)

    return JsonResponse({
        "task_id": task.id,
        "status": task.status,
        "result": task.result if task.successful() else None
    })