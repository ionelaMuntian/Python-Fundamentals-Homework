class EmailNotification:
    def send(self, message):
        print(f"[EMAIL] Subject: Notification\nMessage: {message}\n")


class SMSNotification:
    def send(self, message):
        print(f"[SMS] {message}")


def send_bulk(notifiers, message):
    for notifier in notifiers:
        notifier.send(message)


# Test polymorphism
notifiers = [
    EmailNotification(),
    SMSNotification(),
    EmailNotification()
]

send_bulk(notifiers, "System update will occur at midnight.")
