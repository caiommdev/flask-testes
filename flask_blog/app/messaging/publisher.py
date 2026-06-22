import json
import pika
from flask import current_app


def _get_connection() -> pika.BlockingConnection:
    url = current_app.config["RABBITMQ_URL"]
    return pika.BlockingConnection(pika.URLParameters(url))


def publish_event(exchange: str, routing_key: str, payload: dict) -> None:
    """Publica um evento em um topic exchange do RabbitMQ.

    Abre e fecha a conexão a cada chamada — adequado para baixo volume.
    Para alta frequência, use um pool de conexões ou canal persistente.
    """
    connection = _get_connection()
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
