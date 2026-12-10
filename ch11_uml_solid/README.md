# Розділ 11 — UML та SOLID

Запуск тестів: `python -m pytest ch11_uml_solid`
Перегенерація діаграм: `python ch11_uml_solid/make_diagrams.py` (потрібен Pillow)

| Задача | Принцип | Модулі | Тести |
|---|---|---|---|
| 11.1 діаграма → код | UML | `library.py`, `library_models.py`, `library_errors.py` | `test_library.py` |
| 11.2 код → діаграма | UML | `diagram_11_2.png` | — |
| 11.3 сценарій → діаграма | UML | `diagram_11_3.png` | — |
| 11.4 | S | `report.py`, `report_savers.py` | `test_report.py` |
| 11.5 | O | `pricing.py`, `employee_discount.py` | `test_pricing.py` |
| 11.6 | L | `shapes_lsp.py` | `test_shapes_lsp.py` |
| 11.7 | I | `machines.py` | `test_machines.py` |
| 11.8 | D | `order_service.py` | `test_order_service.py` |
| 11.9 | S + O | `payroll.py`, `payroll_io.py` | `test_payroll.py` |
| 11.10 | S+O+L+I+D | `registration.py`, `registration_impl.py` | `test_registration.py` |

Кожен модуль має демонстраційний блок `if __name__ == "__main__":`.
У кожному рефакторингу «поганий» код залишено поруч (`LegacyReport`,
`price_legacy`, `BadSquare`, `LegacyOrderService`, `GodEmployee`), а тести
порівнюють з ним поведінку — це доводить, що вона збереглась.

## Задача 11.1 — відповідь

`Library` зберігає книги й читачів (агрегація) та журнал позик `Loan`
(композиція). `lend` кидає `BookNotFoundError`, `BookNotAvailableError`
або `MemberNotRegisteredError` (усі успадковують `LibraryError`).
Приватне `-available` у `Book` доступне лише через `is_available`.

## Задача 11.2 — діаграма класів

![11.2](diagram_11_2.png)

Обґрунтування зв'язків:
* `Order *-- OrderLine` (1 до *) — композиція: `Order` сам створює рядки у `_lines`;
* `Customer o-- Order` (1 до *) — агрегація: замовлення лежать у `Customer.orders`, але створюються ззовні; `Order.customer` — зворотна асоціація;
* `OrderLine --> Product` (* до 1) — асоціація, продукт існує незалежно;
* `Order ..> Payment` — залежність (параметр методу `pay`);
* `CardPayment`, `CashPayment` `--|> Payment` — успадкування від абстрактного класу.

Видимість: `+` публічні, `-` приватні (`_price`, `_lines`).

## Задача 11.3 — діаграма послідовності

![11.3](diagram_11_3.png)

Блок `alt`: при успішній оплаті — `Notifier.send`, при відмові — `Repository.cancel`.

Mermaid-версії обох діаграм — у файлі [розв'язки-діаграми.md](розв'язки-діаграми.md).
