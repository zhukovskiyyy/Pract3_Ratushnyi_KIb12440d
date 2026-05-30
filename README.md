# Практична робота №3

## Метакласи, дескриптори, декоратори та патерни проєктування в Python

### Опис

У цьому репозиторії міститься виконання практичної роботи №3 з дисципліни Python.

Тема роботи:

**«Метакласи, дескриптори, декоратори та патерни проєктування в Python»**

У проєкті реалізовано:

* метакласи (`type`, `PluginMeta`, `SingletonMeta`);
* автоматичну реєстрацію класів;
* дескриптори (`__get__`, `__set__`, `__set_name__`);
* `__init_subclass__`;
* декоратори функцій;
* декоратори класів;
* `functools.wraps`;
* `dataclass`;
* патерни проєктування:

  * Singleton
  * Factory Method
  * Observer
  * Strategy
  * MVC

---

## Структура проєкту

```text
PR3_Python_Metaclasses/
│── practical_03_task_1_1.py
│── practical_03_task_1_2.py
│── practical_03_task_2_1.py
│── practical_03_task_2_2.py
│── practical_03_task_3_1.py
│── practical_03_task_3_2.py
│── requirements.txt
│── README.md
```

---

## Запуск файлів

### Завдання 1.1 — Метаклас плагінів

```bash
python practical_03_task_1_1.py
```

### Завдання 1.2 — Дескриптори та **init_subclass**

```bash
python practical_03_task_1_2.py
```

### Завдання 2.1 — Декоратори функцій

```bash
python practical_03_task_2_1.py
```

### Завдання 2.2 — Декоратори класів

```bash
python practical_03_task_2_2.py
```

### Завдання 3.1 — Singleton + Factory Method

```bash
python practical_03_task_3_1.py
```

### Завдання 3.2 — Observer + Strategy + MVC

```bash
python practical_03_task_3_2.py
```

---

## Реалізований функціонал

### Завдання 1.1

* `PluginMeta(type)`
* автоматична реєстрація плагінів;
* фабричний метод;
* динамічний клас через `type()`.

### Завдання 1.2

* `__set_name__()`;
* `__get__()`;
* `__set__()`;
* `__init_subclass__()`;
* типізовані дескриптори.

### Завдання 2.1

* `@cache`;
* `@rate_limit`;
* `@log`;
* `functools.wraps`.

### Завдання 2.2

* `@auto_repr`;
* `@frozen`;
* `@log_methods`;
* immutable object.

### Завдання 3.1

* Singleton через metaclass;
* Factory Method;
* абстрактні класи (`ABC`).

### Завдання 3.2

* Observer;
* Strategy;
* MVC;
* `@dataclass`.

---

## Вимоги

* Python 3.x

---

## Автор

**Ратушний Максим**
