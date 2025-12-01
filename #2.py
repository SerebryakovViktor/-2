import itertools
import re

def truth_table(expression):
    """
    Строит таблицу истинности для логического выражения
    
    Поддерживаемые операции:
    - & (AND)
    - | (OR)
    - ~ (NOT)
    - -> (implication)
    - <-> (equivalence)
    """
    # Извлекаем переменные из выражения
    variables = sorted(set(re.findall(r'[A-Za-z]', expression)))
    n = len(variables)
    
    # Заменяем операторы для Python
    expr_python = expression.replace('&', ' and ')
    expr_python = expr_python.replace('|', ' or ')
    expr_python = expr_python.replace('~', ' not ')
    expr_python = expr_python.replace('->', ' <= ')  # a->b эквивалентно not a or b
    expr_python = expr_python.replace('<->', ' == ')
    
    print(f"Выражение: {expression}")
    print("Таблица истинности:")
    
    # Заголовок таблицы
    header = " | ".join(variables + ["Result"])
    separator = "-" * (len(header) + 4)
    print(separator)
    print(header)
    print(separator)
    
    # Генерируем все комбинации значений
    for values in itertools.product([False, True], repeat=n):
        # Создаем контекст для переменных
        context = dict(zip(variables, values))
        
        # Вычисляем выражение
        try:
            result = eval(expr_python, {}, context)
        except:
            result = "ERROR"
        
        # Форматируем вывод
        row = " | ".join([str(int(v)) for v in values] + [str(int(result) if isinstance(result, bool) else result)])
        print(row)
    
    print(separator)
    return variables

# Пример использования
if __name__ == "__main__":
    # Примеры выражений
    expressions = [
        "A & B",
        "A | B",
        "~A",
        "A -> B",
        "(A & B) | (~A & ~B)"
    ]
    
    for expr in expressions:
        print("\n" + "="*50)
        truth_table(expr)
        print("="*50)
