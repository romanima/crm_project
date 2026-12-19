from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from crm_project.roles import GROUP_MANAGER, GROUP_MARKETER, GROUP_OPERATOR
from customers.models import Customer
from products.models import Product
from leads.models import Lead
from contracts.models import Contract
from advertisements.models import Advertisement
from properties.models import Property
from django.contrib.auth.models import Permission

User = get_user_model()

PRODUCTS = [
    ('Студия у метро', 'Уютная студия 25 м² рядом с метро', 3500000),
    ('Двушка с ремонтом', 'Двухкомнатная с евроремонтом, 54 м²', 5900000),
    ('Загородный дом', 'Дом 120 м² на участке 8 соток', 8500000),
    ('Однушка в новостройке', 'Студия 32 м², сдана, ключи сразу', 4100000),
    ('Трёшка с видом на парк', 'Три комнаты, 78 м², окна в парк', 9200000),
    ('Коттедж у озера', 'Двухэтажный коттедж 160 м², до озера 300 м', 12750000),
    ('Евродвушка в ЖК Ясно', 'Европланировка 48 м², 14 этаж', 6700000),
    ('Участок под ИЖС', '10 соток, свет и газ по границе', 1900000),
    ('Пентхаус с террасой', 'Пентхаус 95 м², терраса 30 м²', 15800000),
    ('Таунхаус в Подмосковье', 'Таунхаус 140 м², два машиноместа', 10900000),
    ('Квартира у школы', 'Двушка 52 м², до школы 200 м', 5300000),
    ('Дача с баней', 'Дом 70 м² на участке 6 соток, баня', 4750000),
    ('Трёшка в кирпичном доме', '76 м², кирпичный дом 2019 года', 8100000),
    ('Гараж-бокс охраняемый', 'Бокс 18 м², охрана, видеонаблюдение', 750000),
    ('Апартаменты у набережной', 'Апартаменты 44 м², панорамные окна', 7200000),
]

CUSTOMERS = [
    ('Иван Петров', '+7-900-111-22-33', 'ivan@example.com'),
    ('Мария Смирнова', '+7-900-222-33-44', 'maria@example.com'),
    ('Алексей Фомин', '+7-900-555-66-77', 'fomin@example.com'),
    ('Ольга Крайнова', '+7-900-666-77-88', 'krainova@example.com'),
    ('Дмитрий Панов', '+7-900-777-88-99', 'panov@example.com'),
    ('Елена Гурова', '+7-900-888-99-00', 'gurova@example.com'),
    ('Сергей Мальцев', '+7-901-111-00-11', 'maltsev@example.com'),
    ('Наталья Зимина', '+7-901-222-11-22', 'zimina@example.com'),
    ('Павел Черных', '+7-901-333-22-33', 'chernykh@example.com'),
    ('Юлия Стрельцова', '+7-901-444-33-44', 'streltsova@example.com'),
    ('Андрей Логинов', '+7-901-555-44-55', 'loginov@example.com'),
    ('Ксения Маркова', '+7-901-666-55-66', 'markova@example.com'),
    ('Виктор Овчинников', '+7-901-777-66-77', 'ovchinnikov@example.com'),
    ('Дарья Белова', '+7-901-888-77-88', 'belova@example.com'),
    ('Роман Тарасов', '+7-901-999-88-99', 'tarasov@example.com'),
]

LEADS = [
    ('Олег Кузнецов', '+7-900-333-44-55', 'oleg@example.com', 'new', 'Яндекс Директ', 0),
    ('Татьяна Волкова', '+7-900-444-55-66', 'tatyana@example.com', 'refused', 'Авито', 1),
    ('Николай Ершов', '+7-902-111-22-33', 'ershov@example.com', 'converted', 'Сайт', 2),
    ('Анна Плотникова', '+7-902-222-33-44', 'plotnikova@example.com', 'new', 'Яндекс Директ', 3),
    ('Максим Юдин', '+7-902-333-44-55', 'yudin@example.com', 'refused', 'Циан', 4),
    ('Вера Шестакова', '+7-902-444-55-66', 'shestakova@example.com', 'converted', 'Сайт', 5),
    ('Григорий Осипов', '+7-902-555-66-77', 'osipov@example.com', 'new', 'Авито', 6),
    ('Любовь Карпова', '+7-902-666-77-88', 'karpova@example.com', 'refused', 'Яндекс Директ', 7),
    ('Илья Бирюков', '+7-902-777-88-99', 'biryukov@example.com', 'converted', 'Сайт', 8),
    ('Светлана Крылова', '+7-902-888-99-00', 'krylova@example.com', 'new', 'Циан', 9),
    ('Тимур Абдулов', '+7-902-999-00-11', 'abdulov@example.com', 'refused', 'Авито', 10),
    ('Полина Носова', '+7-903-111-22-44', 'nosova@example.com', 'converted', 'Яндекс Директ', 11),
    ('Валентин Демин', '+7-903-222-33-55', 'demin@example.com', 'new', 'Сайт', 12),
    ('Зоя Лебедева', '+7-903-333-44-66', 'lebedeva@example.com', 'refused', 'Циан', 13),
    ('Кирилл Савельев', '+7-903-444-55-77', 'savelyev@example.com', 'new', 'Авито', 14),
]

# бюджеты рекламных кампаний по индексу продукта
BUDGETS = [15000, 25000, 40000, 12000, 30000, 55000, 20000, 8000,
           60000, 45000, 18000, 22000, 27000, 5000, 35000]

# каждому клиенту — объявление, с которого он пришёл (по индексу)
CUSTOMER_ADS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

# контракты: (индекс клиента, индекс продукта)
CONTRACTS = [
    (0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
    (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12), (13, 13), (14, 14),
]

PROPERTIES = [
    ('Квартира на Ленина', 'ул. Ленина, 10', 4200000, 45, 2),
    ('Дом в Загородном', 'Загородный, Садовая 5', 7800000, 110, 4),
    ('Студия на Гагарина', 'ул. Гагарина, 3', 3600000, 28, 1),
    ('Двушка на Вокзальной', 'ул. Вокзальная, 21', 5650000, 52, 2),
    ('Трёшка на Мира', 'ул. Мира, 47', 8850000, 80, 3),
    ('Коттедж в Берёзовом', 'КП Берёзовый, д. 12', 13200000, 175, 5),
    ('Евродвушка в Центре', 'ул. Центральная, 2к1', 6450000, 46, 2),
    ('Участок в Сосновке', 'Сосновка, ул. Лесная 8', 1850000, 0, 0),
    ('Пентхаус на Победы', 'пр. Победы, 19', 15400000, 92, 3),
    ('Таунхаус в Гринвилле', 'КП Гринвилл, д. 34', 10650000, 138, 4),
    ('Однушка у Парка', 'ул. Парковая, 15', 3950000, 31, 1),
    ('Дача у Речки', 'д. Приречье, ул. Набережная 4', 4600000, 72, 2),
    ('Трёшка в Дубраве', 'ЖК Дубрава, к. 2', 7950000, 74, 3),
    ('Гараж в Южном', 'ул. Южная, ГСК 7, бокс 12', 780000, 0, 0),
    ('Апартаменты на Набережной', 'наб. Каменки, 1', 7150000, 44, 1),
]


class Command(BaseCommand):
    help = 'Заливает тестовые данные: пользователи с ролями, продукты, клиенты, лиды, контракты, объявления, объекты'

    def handle(self, *args, **options):
        # --- Группы ролей ---
        from django.contrib.auth.models import Group

        for name in (GROUP_MANAGER, GROUP_MARKETER, GROUP_OPERATOR):
            Group.objects.get_or_create(name=name)

        # --- Пользователи с ролями ---
        users = {
            'manager': User.objects.get_or_create(
                username='manager', defaults={'first_name': 'Анна'},
            )[0],
            'marketer': User.objects.get_or_create(
                username='marketer', defaults={'first_name': 'Борис'},
            )[0],
            'operator': User.objects.get_or_create(
                username='operator', defaults={'first_name': 'Вера'},
            )[0],
        }
        users['manager'].groups.add(Group.objects.get(name=GROUP_MANAGER))
        users['manager'].is_staff = True
        users['manager'].save()
        users['marketer'].groups.add(Group.objects.get(name=GROUP_MARKETER))
        users['operator'].groups.add(Group.objects.get(name=GROUP_OPERATOR))
        for u in users.values():
            u.set_password('test12345')
            u.save()
        self.stdout.write('Пользователи и группы готовы')



        from django.apps import apps

        def perms(app_label, *actions):
            # кодина права = действие_имя_модели (единственное число):
            # view_advertisement, а не view_advertisements
            qs = Permission.objects.none()
            for model in apps.get_app_config(app_label).get_models():
                qs |= Permission.objects.filter(
                    content_type__app_label=app_label,
                    codename__in=[f'{a}_{model._meta.model_name}' for a in actions],
                )
            return qs

        PERMS_BY_ROLE = {
            GROUP_MANAGER: Permission.objects.all(),  # менеджер видит всё
            GROUP_MARKETER: perms('advertisements', 'view', 'change')
                | perms('leads', 'view', 'change')
                | perms('customers', 'view')
                | perms('properties', 'view'),
            GROUP_OPERATOR: perms('leads', 'view', 'add', 'change')
                | perms('customers', 'view', 'add')
                | perms('contracts', 'view'),
        }
        for group_name, group_perms in PERMS_BY_ROLE.items():
            Group.objects.get(name=group_name).permissions.set(group_perms)
        self.stdout.write('Права групп выданы')


        # --- Продукты ---
        products = []
        for name_, desc, price in PRODUCTS:
            product, _ = Product.objects.get_or_create(
                name=name_,
                defaults={'description': desc, 'price': price},
            )
            products.append(product)
        self.stdout.write(f'Продукты: {len(products)}')

        # --- Объявления (сначала они, чтобы лидам и клиентам было к чему привязаться) ---
        marketer = users['marketer']
        ads = {}
        for idx, product in enumerate(products):
            ad, _ = Advertisement.objects.get_or_create(
                product=product,
                defaults={
                    'title': product.name,
                    'description': f'Продаётся «{product.name}». Звоните!',
                    'author': marketer,
                    'budget': BUDGETS[idx],
                },
            )
            # выправляем существующую запись к правильному виду
            ad.title = product.name
            ad.budget = BUDGETS[idx]
            ad.save()
            ads[idx] = ad
        self.stdout.write(f'Объявления: {len(ads)}')

        # --- Клиенты ---
        customers = []
        for name, phone, email in CUSTOMERS:
            customer, _ = Customer.objects.get_or_create(
                name=name,
                defaults={'phone': phone, 'email': email},
            )
            # (пере)привязываем к объявлению
            Customer.objects.filter(pk=customer.pk).update(
                advertisement=ads[CUSTOMER_ADS[len(customers)]],
            )
            customers.append(customer)
        self.stdout.write(f'Клиенты: {len(customers)}')

        # --- Лиды ---
        operator = users['operator']
        for name, phone, email, status, source, ad_idx in LEADS:
            lead, _ = Lead.objects.get_or_create(
                name=name,
                defaults={'phone': phone, 'email': email},
            )
            Lead.objects.filter(pk=lead.pk).update(
                status=status,
                source=source,
                advertisement=ads[ad_idx],
                operator=operator,
            )
        self.stdout.write(f'Лиды: {len(LEADS)}')

        # --- Контракты ---
        for i, (cust_idx, prod_idx) in enumerate(CONTRACTS, 1):
            Contract.objects.get_or_create(
                number=f'K-2026-{i:03d}',
                defaults={
                    'customer': customers[cust_idx],
                    'product': products[prod_idx],
                    'amount': products[prod_idx].price,
                },
            )
        self.stdout.write(f'Контракты: {len(CONTRACTS)}')

        # --- Объекты недвижимости ---
        for title, address, price, area, rooms in PROPERTIES:
            Property.objects.get_or_create(
                title=title,
                defaults={'address': address, 'price': price, 'area': area, 'rooms': rooms},
            )
        self.stdout.write(f'Объекты недвижимости: {len(PROPERTIES)}')

        self.stdout.write(self.style.SUCCESS('Тестовые данные загружены'))
