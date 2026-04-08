import dlt
import requests
from database import pipeline
from datetime import datetime

MOCK_SERVER_URL = "http://mock-server:5000/api/customers"


@dlt.resource(
    name="customers",
    write_disposition="merge",
    primary_key="customer_id",
)
def customers_resource():
    page = 1
    limit = 10

    while True:
        response = requests.get(MOCK_SERVER_URL, params={"page": page, "limit": limit})

        if response.status_code != 200:
            raise Exception("Failed to fetch data")

        result = response.json()
        data = result.get("data", [])

        if not data:
            break

        for row in data:
            if row.get("date_of_birth"):
                row["date_of_birth"] = datetime.strptime(
                    row["date_of_birth"], "%Y-%m-%d"
                ).date()

            yield row

        if len(data) < limit:
            break

        page += 1


def run_pipeline():
    data = list(customers_resource())
    pipeline.run(customers_resource())

    return len(data)
