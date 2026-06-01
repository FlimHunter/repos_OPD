import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook

def parse():
    url = "https://www.xcom-shop.ru/catalog/kompyuternye_komplektyyuschie/operativnaya_pamyat/"
    response = requests.get(url)
    print(response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")

    items = soup.find_all("div", class_="catalog_item catalog_item--list")

    wb = Workbook()
    ws = wb.active
    ws.title = "RAM"

    ws.append([
        "Название",
        "Цена",
        "Код товара",
        "Тип памяти",
        "Объём памяти",
        "Кол-во модулей"
    ])

    for item in items:
        try:
            name_tag = item.find("a", class_="catalog_item__name")
            name = name_tag.get_text(strip=True) if name_tag else "Нет названия"
            price = item.get("data-price", "Нет цены")
            code = item.get("data-id", "Нет кода")
            specs = item.find_all("div", class_="catalog_item__description-item")

            memory_type = "Не найдено"
            capacity = "Не найдено"
            modules = "Не найдено"

            for spec in specs:
                text = spec.get_text()

                if "Тип памяти" in text:
                    memory_type = text.split(":")[-1].replace(";", "").strip()

                elif "Объем" in text:
                    capacity = text.split(":")[-1].replace(";", "").strip()

                elif "Модулей в комплекте" in text:
                    modules = text.split(":")[-1].replace(";", "").strip()

            ws.append([
                name,
                price,
                code,
                memory_type,
                capacity,
                modules
            ])

        except Exception as e:
            print("Ошибка:", e)

    wb.save("ram.xlsx")

if __name__ == "__main__":
    parse()