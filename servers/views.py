from django.shortcuts import render
from django.http import HttpResponse
from servers.singleton import AuditLogger
from servers.models import AuditEventFactory


def index(request):
    logger = AuditLogger()

    # Создаём события разных типов через фабрику
    events = []
    try:
        events.append(AuditEventFactory.create("select", "ivanov", "users"))
        events.append(AuditEventFactory.create("insert", "petrov", "orders"))
        events.append(AuditEventFactory.create("update", "sidorov", "products"))
        events.append(AuditEventFactory.create("delete", "admin", "logs"))
    except ValueError as error:
        return HttpResponse(f"Ошибка фабрики: {error}", status=400)

    # Пишем события в единый журнал
    for event in events:
        logger.log(type(event).__name__, event.get_info())

    # Второй "экземпляр" — на самом деле тот же самый объект
    second_logger = AuditLogger()

    events_html = "".join(f"<li>{event.get_info()}</li>" for event in events)

    html = f"""
    <h1>Система аудита действий в БД</h1>

    <h2>Singleton: AuditLogger</h2>
    <p>id(logger) = {id(logger)}</p>
    <p>id(second_logger) = {id(second_logger)}</p>
    <p>logger is second_logger: <b>{logger is second_logger}</b></p>

    <h2>Factory: AuditEventFactory</h2>
    <p>Доступные типы: {AuditEventFactory.get_available_types()}</p>
    <ul>{events_html}</ul>

    <p>Всего записей в журнале: {len(logger.get_logs())}</p>
    <p><a href="/servers/logs/">Открыть журнал аудита</a></p>
    """
    return HttpResponse(html)


def logs(request):
    logger = AuditLogger()
    records = logger.get_logs()

    if not records:
        rows = "<tr><td colspan='4'>Журнал пуст</td></tr>"
    else:
        rows = "".join(
            f"<tr><td>{r['id']}</td><td>{r['time']}</td>"
            f"<td>{r['event_type']}</td><td>{r['message']}</td></tr>"
            for r in records
        )

    stats = logger.get_stats()

    html = f"""
    <h1>Журнал аудита</h1>
    <p>id(AuditLogger) = {id(logger)}</p>
    <table border="1" cellpadding="5">
        <tr><th>#</th><th>Время</th><th>Тип</th><th>Событие</th></tr>
        {rows}
    </table>
    <h3>Статистика по типам</h3>
    <p>{stats}</p>
    <p><a href="/servers/">На главную</a></p>
    """
    return HttpResponse(html)


def create_event(request, event_type):
    logger = AuditLogger()
    try:
        event = AuditEventFactory.create(event_type, "guest", "test_table")
    except ValueError as error:
        return HttpResponse(f"Ошибка: {error}", status=400)

    logger.log(type(event).__name__, event.get_info())
    return HttpResponse(
        f"Создано событие: {event.get_info()}<br>"
        f"<a href='/servers/logs/'>Посмотреть журнал</a>"
    )
