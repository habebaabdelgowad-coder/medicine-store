"""Core: Observer pattern (system events)."""


class EventObserver:
    """Observer interface for system events."""
    def update(self, event_type: str, payload: dict):
        raise NotImplementedError


class AllergyAlertObserver(EventObserver):
    def __init__(self):
        self.alerts = []

    def update(self, event_type: str, payload: dict):
        if event_type == "allergy_conflict":
            self.alerts.append(
                f"Allergy warning: '{payload.get('medicine')}' conflicts with "
                f"recorded allergy '{payload.get('allergy')}'."
            )


class OrderStatusObserver(EventObserver):
    def __init__(self):
        self.notifications = []

    def update(self, event_type: str, payload: dict):
        if event_type == "order_status_changed":
            self.notifications.append(
                f"Order {payload.get('order_code')} status updated to '{payload.get('status')}'."
            )


class SystemEventSubject:
    """Subject that notifies registered observers when events happen."""
    def __init__(self):
        self._observers: list[EventObserver] = []

    def attach(self, observer: EventObserver):
        if observer not in self._observers:
            self._observers.append(observer)

    def notify(self, event_type: str, payload: dict):
        for obs in self._observers:
            obs.update(event_type, payload)


# Shared instance used across modules
event_subject = SystemEventSubject()
allergy_observer = AllergyAlertObserver()
order_observer = OrderStatusObserver()
event_subject.attach(allergy_observer)
event_subject.attach(order_observer)
