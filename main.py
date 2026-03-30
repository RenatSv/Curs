import requests


class CurrencyConverter:
    def __init__(self, rate_uah_to_usd: float):
        self.rate_uah_to_usd = rate_uah_to_usd

    @classmethod
    def from_nbu(cls):
        url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        usd_rate = None
        for currency in data:
            if currency.get("cc") == "USD":
                usd_rate = currency.get("rate")
                break

        if usd_rate is None:
            raise ValueError("Не вдалося знайти курс долара США.")

        return cls(usd_rate)

    def convert_uah_to_usd(self, amount_uah: float) -> float:
        return amount_uah / self.rate_uah_to_usd


def main():
    try:
        converter = CurrencyConverter.from_nbu()
        amount_uah = float(input("Введіть суму в гривнях: "))
        amount_usd = converter.convert_uah_to_usd(amount_uah)

        print(f"Поточний курс USD: {converter.rate_uah_to_usd:.4f} грн")
        print(f"{amount_uah:.2f} грн = {amount_usd:.2f} USD")

    except requests.RequestException:
        print("Помилка під час отримання даних з сайту НБУ.")
    except ValueError as e:
        print(f"Помилка: {e}")


if __name__ == "__main__":
    main()