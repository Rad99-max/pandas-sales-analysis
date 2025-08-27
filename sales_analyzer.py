import pandas as pd

# Указываем путь и название файла с данными
DATA_PATH = 'data/train.csv'

#-------------------------------------------------
# Загружаем данные из CSV-файла в pandas DataFrame.
#-------------------------------------------------
def load_data(path):
    try:
        df = pd.read_csv(path, encoding='windows-1251')
        print("Данные успешно загружены.")
        return df
    except FileNotFoundError:
        print(f"Ошибка: Файл не найден по пути {path}")
        return None

#---------------------------------------------------
# Проверяет наличие и выводит количество дубликатов.
#---------------------------------------------------
def check_for_duplicates(df):
    duplicate_count = df.duplicated().sum()
    # df.duplicated() возвращает boolean-серию: True для каждой
    # дублирующейся строки
    # .sum() просто считает количество True
    if duplicate_count > 0:
        print(f"Обнаружено {duplicate_count} дублирующихся строк.")
        df = df.drop_duplicates()
        print(f"Удалено {duplicate_count} дублирующихся строк.")
    else:
        print("Дублирующихся строк не обнаружено.")
    return df

#-----------------------------------------------
# Приводит названия колонок к змеиному_регистру.
#-----------------------------------------------
def clean_column_names(df):
    # Создаем копию, чтобы не изменять оригинальный DataFrame
    # в других функциях
    df_cleaned = df.copy()

    df_cleaned.columns = df_cleaned.columns.str.replace(' ', '_').str.replace('-', '_').str.lower()
    # df.columns.str.replace(' ', '_') -> заменяет пробелы на _
    # .str.replace('-', '_') -> заменяет дефисы на _
    # .str.lower() -> приводит все к нижнему регистру

    print("Названия колонок были очищены.")
    return df_cleaned

#---------------------------------------------
# Преобразует колонки с датами в тип datetime.
#---------------------------------------------
def convert_date_columns(df):
    df_converted = df.copy()

    df_converted['order_date'] = pd.to_datetime(df_converted['order_date'], dayfirst=True, errors='coerce')
    df_converted['ship_date'] = pd.to_datetime(df_converted['ship_date'], dayfirst=True, errors='coerce')
    # pd.to_datetime() - мощная функция pandas для
    # преобразования в дату
    # dayfirst=True - это команда pandas: "Считай, что первая
    # цифра - это день". Это решит проблему с неоднозначностью
    # errors='coerce' - если pandas не сможет распознать
    # какую-то дату,он не выдаст ошибку, а поставит на это место
    # специальное значение NaT (Not a Time)

    print("Колонки с датами преобразованы в datetime.")
    return df_converted

#-------------------------------------------------------------
# Сообщает о количестве пропущенных значений в каждой колонке.
#-------------------------------------------------------------
def report_missing_values(df):
    missing_counts = df.isnull().sum()
    # .isnull() создает маску True/False, .sum() считает
    # количество True

    # Выбираем только те колонки, где пропусков больше нуля
    missing_counts = missing_counts[missing_counts > 0]
    if not missing_counts.empty:
        print("\nОбнаружены пропущенные значения:")
        print(missing_counts)
    else:
        print("Пропущенных значений не обнаружено.")
    return df

#---------------------------------------------------
# Проводит анализ данных и выводит ключевые инсайты.
#---------------------------------------------------
def analyze_data(df):
    print("\n--- НАЧАЛО АНАЛИЗА ДАННЫХ ---")

    # --- Вопрос 1: Какова общая выручка? ---
    # Выбираем колонку 'sales' и считаем сумму ее значений
    total_sales = df['sales'].sum()
    print(f"1. Общая выручка за весь период: ${total_sales:,.2f}")
    # :.2f - это форматирование, чтобы показать 2 знака после
    # запятой

    # --- Вопрос 2: Каковы продажи по годам? ---
    # 2.1. Создаем колонку 'order_year'
    df['order_year'] = df['order_date'].dt.year
    # .dt.year извлекает год из колонки типа datetime

    # 2.2. Группируем по году и считаем сумму продаж
    sales_by_year = df.groupby('order_year')['sales'].sum()
    # .groupby('order_year') - аналог GROUP BY в SQL
    # ['sales'].sum() - какую колонку и как агрегировать

    print("\n2. Выручка по годам:")
    for year, total_sales in sales_by_year.items():
        print(f"   - {year}: ${total_sales:,.2f}")
    # sales_by_year.items() позволяет пройтись по парам
    # (индекс, значение)

    # 2.3. Находим год с максимальной выручкой
    best_year = sales_by_year.idxmax()
    # .idxmax() - метод, который возвращает ИНДЕКС максимального
    # значения
    print(f"   -> Год с самой большой выручкой: {best_year}")

    # --- Вопрос 3: Какой сегмент самый прибыльный? ---
    # 3.1. Группируем по 'segment' и считаем сумму продаж
    sales_by_segment = df.groupby('segment')['sales'].sum()

    print("\n3. Выручка по сегментам клиентов:")
    for segment, total_sales in sales_by_segment.items():
        print(f"   - {segment}: ${total_sales:,.2f}")

    # 3.2. Находим самый прибыльный сегмент
    best_segment = sales_by_segment.idxmax()
    print(f"   -> Самый прибыльный сегмент: {best_segment}")

#------------------------------------
# Главная функция для анализа данных.
#------------------------------------
def main():
    sales_df_raw = load_data(DATA_PATH)

    if sales_df_raw is not None:
        # Вызываем функцию очистки дублирующихся строк
        sales_df = check_for_duplicates(sales_df_raw)

        # Вызываем функцию очистки названия колонок
        sales_df = clean_column_names(sales_df)

        # Вызов функции преобразования колонки даты
        sales_df = convert_date_columns(sales_df)

        # Теперь будем работать с очищенным sales_df
        # 1. Показать первые 5 строк, чтобы увидеть структуру
#        print("\nПервые 5 строк данных:")
#        print(sales_df.head())

        # 2. Показать общую информацию: типы колонок и количество
        # непустых значений
#        print("\nОбщая информация о DataFrame:")
#        sales_df.info()

        # 3. Показать описательную статистику для числовых колонок
#        print("Описательная статистика:")
#        print(sales_df.describe())

        # 4. Вызов функции обнаружения пропущенных значений
#        report_missing_values(sales_df)

#        print("\n--- Исследование Order ID ---")
#        problematic_orders = sales_df.loc[sales_df['order_date'].isnull()].head()
#        print("Примеры заказов с пропущенной датой:")
#        print(problematic_orders[['order_id', 'order_date', 'ship_date']])

#        print("\n--- Сравнение ID и дат на 'хороших' данных ---")

        # 1. Выбираем только те строки, где обе даты присутствуют.
#        good_data = sales_df.dropna(subset=['order_date', 'ship_date'])
        # .dropna() - удаляет строки с любыми пропущенными значениями
        # subset=[...] - говорит .dropna() смотреть на пропуски
        # только в этих колонках

        # 2. Создаем новую колонку с годом из ID для наглядности
#        good_data = good_data.copy() # Создаем копию, чтобы
                                     # избежать предупреждения
#        good_data['year_from_id'] = good_data['order_id'].str.split('-').str[1]

        # 3. Выводим на экран нужные нам колонки для первых
        # 10 'хороших' строк
#        print(good_data[['order_id', 'year_from_id',
#                         'order_date', 'ship_date']].head(10))

        analyze_data(sales_df)

if __name__ == "__main__":
    main()