"""Tienda Facturas: genera la factura de cada venta y la guarda en S3."""
from datetime import date

import boto3

from config import AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, BUCKET

s3 = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name="us-east-1",
)


def guardar_factura(numero: int, cliente: str, total: int) -> str:
    texto = f"Factura {numero}\n{date.today()}\n{cliente}\nTotal: ${total:,}"
    clave = f"facturas/{numero}.txt"
    s3.put_object(Bucket=BUCKET, Key=clave, Body=texto.encode())
    return clave


if __name__ == "__main__":
    print(guardar_factura(1001, "Ferretería El Tornillo", 92772))
