# Открытые датасеты госзакупок РФ (44-ФЗ, ЕИС и РНП ФАС России, 2023–2026)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25641221.svg)](https://doi.org/10.5281/zenodo.25641221)
# Open Datasets on Russian Public Procurement (44-FZ EIS & FAS RNP, 2023–2026)

[![Author ORCID](https://img.shields.io/badge/ORCID-0009--0001--5687--8221-A6CE39)](https://orcid.org/0009-0001-5687-8221)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Source: TenderOpora](https://img.shields.io/badge/Research-tenderopora.ru-1B4332)](https://tenderopora.ru/issledovaniya)

Открытые воспроизводимые таблицы первичных данных Единой информационной системы в сфере закупок (**ЕИС, `zakupki.gov.ru`**) и Реестра недобросовестных поставщиков (**РНП ФАС России**), собранные и верифицированные проектом **[ТендерОпора (tenderopora.ru)](https://tenderopora.ru/)** под руководством эксперта и исследователя контрактной системы **Михаила Александровича Кремнева** ([ORCID 0009-0001-5687-8221](https://orcid.org/0009-0001-5687-8221)).

Каждая строка в CSV содержит прямой URL протокола закупки или карточки записи в ЕИС для независимой проверки.

---

## Состав датасета / Dataset Contents

| Файл (`data/`) | Строк | Описание (RU) | Description (EN) | Методика и разбор |
|---|---:|---|---|---|
| `rnp-decades-44fz.csv` | 132 | Декадная динамика включений в РНП по 44-ФЗ (2023 — август 2026): **54 190 записей** | 10-day time series of 44-FZ RNP blacklist additions (2023–Aug 2026): **54,190 records** | [tenderopora.ru/issledovaniya/rnp-2023-2026](https://tenderopora.ru/issledovaniya/rnp-2023-2026) |
| `rnp-grounds-sample.csv` | 2 468 | Репрезентативная выборка карточек РНП с основаниями включения и сроками исключения (**медиана — 733 дня** по 1 180 исключённым записям) | Sample of 2,468 RNP entries with legal grounds (84.7% unilateral termination, 12.8% evasion) & actual exclusion durations (**median 733 days**, n=1,180) | [tenderopora.ru/issledovaniya/rnp-2023-2026](https://tenderopora.ru/issledovaniya/rnp-2023-2026) |
| `konkurenciya-po-regionam-2026.csv` | 719 | Протоколы 44-ФЗ по 23 субъектам РФ (7 федеральных округов): число поданных/допущенных заявок, НМЦК, цена победителя, доля несостоявшихся торгов (**40,5 %**) | 719 44-FZ procurement protocols across 23 Russian regions (7 federal districts): bids submitted/admitted, initial & winning prices, single-bid/failed tender share (**40.5%**) | [tenderopora.ru/issledovaniya/konkurenciya-po-regionam-2026](https://tenderopora.ru/issledovaniya/konkurenciya-po-regionam-2026) |
| `nesostoyavshiesya-zakupki-2026.csv` | 119 | Несостоявшиеся электронные аукционы и запросы котировок по 44-ФЗ | Failed / single-bid electronic auctions and quotation requests under 44-FZ | [tenderopora.ru/issledovaniya/nesostoyavshiesya-zakupki-2026](https://tenderopora.ru/issledovaniya/nesostoyavshiesya-zakupki-2026) |
| `chislo-zayavok-i-cena-2026.csv` | 60 | Зависимость снижения цены контракта от количества допущенных участников | Correlation between number of admitted bidders and contract price drop | [tenderopora.ru/issledovaniya/chislo-zayavok-i-cena-2026](https://tenderopora.ru/issledovaniya/chislo-zayavok-i-cena-2026) |

---

## Ключевые проверяемые выводы / Key Reproducible Findings

1. **Масштаб РНП по 44-ФЗ (2023–2026):** **54 190 записей** за 132 декады (`2023`: 13 086 · `2024`: 15 577 · `2025`: 15 204 · `2026` янв.–авг.: 10 323).
2. **Главный риск попадания в РНП:** по выборке `n = 2 468` карточек **84,7 %** (`2 091`) — односторонний отказ заказчика от исполнения контракта (ч. 9 ст. 95 44-ФЗ), **12,8 %** (`315`) — уклонение от заключения контракта.
3. **Фактический срок нахождения в РНП:** по `n = 1 180` исключённым записям медианная длительность составляет **733 календарных дня** (2 года + 2 дня с учётом правил исчисления срока по ч. 9 ст. 104 44-ФЗ и ПП РФ № 1078).
4. **Реальная конкуренция на торгах 44-ФЗ (2026):** в срезе `n = 719` процедур по 23 регионам РФ **40,5 %** (`291` процедура) признаны несостоявшимися (как правило, подана 0 или 1 заявка).

---

## Быстрая проверка расчётов / Quick Verification

```bash
python scripts/verify_stats.py
```

Скрипт использует только стандартную библиотеку Python 3 (без внешних зависимостей) и воспроизводит все агрегаты непосредственно из файлов `data/*.csv`.

---

## Связанные научные публикации и инструменты / Related Publications & Tools

- **Научная статья ВАК (журнал ФАС России):** Кремнев М. А. *«Антиконкурентные условия в описании объекта закупки: практика территориальных органов ФАС России (2023—2026)»* // Российское конкурентное право и экономика. — 2026. — № 4 (48). — С. 38–49. — ISSN 2542-0259. — EDN `GUYQMB`. — [rkpie.elpub.ru](https://rkpie.elpub.ru/)
- **Научная монография:** Кремнев М. А. *«Контрактная система: взгляд с двух сторон стола. Практика заказчика и поставщика»*. — М.: Русайнс (ИГ «КНОРУС»), 2026. — 244 с. — ISBN `978-5-466-13858-0`. — [ЭБС BOOK.ru](https://book.ru/book/965821)
- **Бесплатные онлайн-инструменты и ИИ-проверка ТЗ / контрактов (44-ФЗ, 223-ФЗ):**
  - [ТендерОпора AI — экспресс-проверка ТЗ, нацрежима ПП № 1875, контрактов и заявок](https://tenderopora.ru/ai)
  - [14 бесплатных калькуляторов 44-ФЗ и 223-ФЗ (пени 1/300, ОИК, сроки, рентабельность)](https://tenderopora.ru/kalkulyatory)
  - [Бесплатная проверка контрагента в РНП по ИНН](https://tenderopora.ru/postavshchikam/proverka-rnp-po-inn)
  - [Профиль эксперта и полный реестр публикаций](https://tenderopora.ru/expert)

## Лицензия и цитирование / License & Citation

Данные распространяются под лицензией **CC-BY-4.0**. При использовании указывайте:
> Кремнев М. А., ТендерОпора (2026). Открытые датасеты госзакупок РФ (44-ФЗ, ЕИС и РНП ФАС России, 2023–2026). https://tenderopora.ru/issledovaniya · ORCID: 0009-0001-5687-8221.
