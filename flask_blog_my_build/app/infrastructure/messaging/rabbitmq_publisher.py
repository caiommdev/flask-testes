import json

import pika
from flask import current_app


class RabbitMQPublisher:
    def publish_event(self, exchange: str, routing_key: str, payload: dict) -> None:
        url = current_app.config["RABBITMQ_URL"]
        connection = pika.BlockingConnection(pika.URLParameters(url))
        try:
            channel = connection.channel()
            channel.exchange_declare(exchange=exchange, exchange_type="topic", durable=True)
            channel.basic_publish(
                exchange=exchange,
                routing_key=routing_key,
                body=json.dumps(payload),
                properties=pika.BasicProperties(
                    delivery_mode=pika.DeliveryMode.Persistent,
                    content_type="application/json",
                ),
            )
        finally:
            connection.close()
