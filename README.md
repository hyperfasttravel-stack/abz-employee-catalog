# ABZ Employee Catalog — Онлайн-каталог сотрудников

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

Тестовое задание на позицию Junior Python Developer (abz.agency).

Веб-приложение для просмотра и управления иерархией сотрудников компании с более чем 50 000 сотрудников и 5 уровнями иерархии.

## Стек

- Python 3.15
- Django 6.1
- SQLite (разработка)
- Bootstrap 5
- SortableJS (drag-n-drop)
- Vanilla JS (fetch API, AJAX)

## Функционал

### Часть 1 (обязательная)
- Модель `Employee`: ФИО, должность, дата приёма, зарплата, начальник (self-FK), фото.
- Дерево сотрудников с 5 уровнями иерархии.
- Seeder на 50 000 сотрудников (`python manage.py seed_employees`).

### Часть 2 (опциональная)
- Миграции Django.
- DB seeder.
- Bootstrap 5.
- Страница списка сотрудников с сортировкой по любому полю.
- Поиск по ФИО и должности.
- AJAX-сортировка и поиск без перезагрузки страницы.
- Аутентификация Django (`/login/`, `/logout/`), закрытый раздел.
- CRUD сотрудников (создание, редактирование, удаление), все поля редактируемые.
- Загрузка фото сотрудника + миниатюра в списке.
- Перераспределение подчинённых при смене начальника (в форме редактирования).
- Ленивая загрузка дерева (по клику на `+`, ограничение выдачи 100 записей).
- Drag-n-drop смена начальника в дереве.

## Установка и запуск

bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_employees
python manage.py createsuperuser
python manage.py runserver
Открыть в браузере: http://127.0.0.1:8000/

•/ — дерево сотрудников

•/employees/ — список (после входа)

•/login/ — вход

•/admin/ — админка



## Ограничения
В качестве БД используется SQLite (для простоты запуска). Для продакшена рекомендуется PostgreSQL.

Для drag-n-drop в дереве используется SortableJS; при очень больших ветках возможны задержки (ограничено 100 записями на уровень).

## Пункт 13 
(drag-n-drop смена начальника) реализован через POST /api/reparent/.

## Пункт 11 
(перераспределение подчинённых) реализован при смене начальника через форму редактирования.

## Тестирование
Подробности проверки и известные ограничения — в [TESTING.md](./TESTING.md).

## 📸 Скриншоты интерфейса

<p align="center">
  <img src="screenshots/1.PNG" width="420" />
  <img src="screenshots/2.PNG" width="420" />
  <img src="screenshots/3.PNG" width="420" />
  <img src="screenshots/4.PNG" width="420" />
  <img src="screenshots/5.PNG" width="420" />
  <img src="screenshots/6.PNG" width="420" />
  <img src="screenshots/7.PNG" width="420" />
</p>

## Лицензия
Проект распространяется по лицензии MIT. Подробности — в файле [LICENSE](./LICENSE).




