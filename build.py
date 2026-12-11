# -*- coding: utf-8 -*-
"""Генерирует сайт Yume Fleet из content/CONTENT.md.
Запуск: python3 build.py. Пути относительные, чтобы сайт работал и на GitHub Pages, и на yumefleet.com."""
import re, os, html, datetime, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(ROOT, 'content', 'CONTENT.md'), encoding='utf-8').read()
SRC_KK = open(os.path.join(ROOT, 'content', 'CONTENT.kk.md'), encoding='utf-8').read()
GA_ID = ''      # счётчик Google Analytics для yumefleet.com, например G-XXXXXXX
FB_PIXEL = '585278450875697'   # Meta Pixel ID для yumefleet.com
YM_ID = '114002485'   # Яндекс Метрика для yumefleet.com
FONTS_CSS = open(os.path.join(ROOT, 'assets', 'fonts', 'fonts.css'), encoding='utf-8').read()

def ver(rel):
    """Версия файла по его содержимому: браузер обязан перекачать стили после каждой правки."""
    try:
        return hashlib.md5(open(os.path.join(ROOT, *rel.split('/')), 'rb').read()).hexdigest()[:8]
    except OSError:
        return '1'
CSS_V, JS_V = ver('css/styles.css'), ver('js/main.js')
FS_CSS_V = ver('css/fleetshort.css')
L = 'ru'
UI = {
 'ru': dict(home='Главная', features='Возможности', faq='Вопросы и ответы', dd_open='Раскрыть возможности', all_features='Все возможности', integrations='Интеграции', perehod='Для клиентов Yume Cloud', contacts='Контакты', blog='Блог', app_alt='Приложение водителя Yume Fleet: долг по аренде, оплата через Kaspi, ближайшие платежи, ТО и страховка', demo='Записаться на демо', login='Войти', menu='Основное меню', burger='Меню',
   footer_about='Платформа для управления таксопарком.', product='Продукт', kaspi_pay='Оплата по ссылке Kaspi Pay', login_sys='Войти в систему', docs='Документы',
   doc_list=['Политика конфиденциальности', 'Публичная оферта', 'Пользовательское соглашение', 'Рекуррентные платежи', 'Отмена и возврат платежей', 'Процедура оплаты', 'Удаление аккаунта'], copy='© ТОО «Yume.Cloud», 2026', cloud='Сдаёте инвентарь, а не машины? yume.cloud', wa='Написать в WhatsApp', top='Наверх',
   f_name='Имя', f_name_ph='Как к вам обращаться', f_phone='Телефон', f_cars='Сколько машин в парке', f_cars_opts=['до 10 машин', '10–30 машин', '30–100 машин', '100+ машин'], f_city='Город', f_city_ph='Алматы', f_consent='Согласен на обработку персональных данных в соответствии с', f_policy='политикой конфиденциальности', f_ok='Заявка отправлена', f_ok_sub='Перезвоним в течение 15 минут в рабочее время.',
   cta_eyebrow='Демо', cta_list=['Перезвоним в течение 15 минут в рабочее время', 'Показываем на примере парка вашего размера', 'Данные переносим мы, парк продолжает работать'], cta_wa='Или напишите в WhatsApp', cta_default='Записаться на демо', cta_lead='Покажем систему за 20 минут на примере парка вашего размера.',
   more='Подробнее', step='ШАГ', how='Как это работает', faq_lead='Остальное покажем на демо за 20 минут.', faq_eyebrow='FAQ', wa_btn='Написать в WhatsApp',
   partner='Официальный партнёр Яндекс Про', partner_alt='Яндекс Про', trust=['Посуточно и под выкуп', 'Kaspi Pay без нашей комиссии', 'Подпись через eGov'], hero_alt='Главный экран Yume Fleet: выручка, машины в аренде, долги',
   fl1=('Просрочено · 3 дня', 'Ерлан С. · Chevrolet Cobalt'), fl2=('Новый штраф ПДД', '348 KBA 02 · привязан к водителю'), fl3=('Kaspi Pay · без комиссии', '+ 9 000 ₸ · зачислено в аренду'),
   ledger_head='Аренды · с просрочкой', ledger_live='обновляется в реальном времени', ledger_cols=['Водитель', 'Машина', 'Ставка', 'Баланс'], ledger_foot='Долг по парку сегодня',
   drv_cap1='Оплата по ссылке · уже сейчас', drv_cap2='Приложение водителя', drv_alt1='Страница оплаты аренды по ссылке Kaspi Pay', drv_alt2='Приложение водителя Yume Fleet', soon='скоро',
   bc_type='Аренда под выкуп', bc_price='Стоимость выкупа', bc_saved='Накоплено', bc_left='Осталось', bc_next='Ближайший платёж', bc_next_v='9 000 ₸ · завтра', bc_steps=['Взнос', 'Выкуп', 'Выкуплено'], bc_line='Kaspi · +9 000 ₸ · в выкуп', bc_toast='9 000 ₸ зачислено в выкуп', bc_setup='Аренда под выкуп · 7 200 000 ₸', bc_form='Новая аренда под выкуп', bc_create='Создать аренду', bc_fields=['Водитель', 'Машина', 'Тип', 'Стоимость выкупа', 'Взнос', 'Ставка в день'], bc_vals=['Ерлан С.', '015 ADM 02', 'Аренда под выкуп', '7 200 000 ₸', '1 500 000 ₸', '9 000 ₸'], more_buyout='Подробнее про выкуп', more_fines='Подробнее про штрафы', fines_alt='Карточка штрафа ПДД: нарушение, сумма, машина и водитель', drv_name='Ерлан С.', drv_iin='ИИН ···0123', drv_badge='Надёжный', drv_tabs=['Обзор', 'Аренды', 'Долг', 'Депозит', 'Документы'], drv_rent='Текущая аренда', drv_rent_on='В аренде', drv_per_day='/ день', drv_events_t='Последние события', drv_events=[('Оплата Kaspi', '−9 000 ₸', 'сегодня'), ('Штраф ПДД', '+21 625 ₸', '12 сент'), ('Выдача машины', 'Cobalt', '1 сент')], drv_debt='Долг', drv_deposit='Депозит 50 000 ₸', drv_deposit_t='Депозит', drv_journal_t='Журнал', drv_total='Итого долг', drv_pay_cols=['Операция', 'Когда', 'Сумма'], drv_pay='Принять оплату', drv_parts_t='Состав долга', drv_parts=[('Аренда', '18 000 ₸'), ('Штрафы ПДД', '21 625 ₸'), ('Ущерб', '0 ₸')], drv_pays=[('Аренда', '2 дня', '+18 000 ₸'), ('Оплата Kaspi', 'сегодня', '−9 000 ₸'), ('Штраф ПДД', '12 сент', '+21 625 ₸')], drv_docs_t='Документы', drv_docs=[('Договор аренды', 'подписан', 'ok'), ('Удостоверение', 'до 2028', 'ok'), ('Акт выдачи', '1 сент', '')], veh_tabs=['Обзор', 'ТО и ремонт', 'Осмотры', 'Штрафы ПДД', 'Лизинг'], veh_rent='Текущая аренда', veh_profit='Прибыль', veh_to_card='Техобслуживание', veh_soon='скоро ТО', veh_km_left='км до ТО', fin_head='Должники парка', fin_live='сегодня', fin_cols=['Водитель', 'Машина', 'Просрочка', 'Долг'], fin_rows=[('Ерлан С.', '015 ADM 02', '3 дня', '27 000 ₸'), ('Айбек Т.', '581 MRA 02', '1 день', '12 000 ₸'), ('Асхат Ж.', '348 KBA 02', 'сегодня', '8 500 ₸')], fin_foot='Долг по парку', fin_total='47 500 ₸', fin_toast='9 000 ₸ зачислено · осталось 2 дня', fin_notes=['Новый день: Асхату начислено 8 500 ₸', 'Kaspi: +9 000 ₸ от Ерлана', 'Наличные: 8 500 ₸ отметил менеджер'], veh_docs_t='Сроки и документы', veh_docs=[('Страховка ОГПО', 'до 12 ноя', 'ok', 'действует'), ('Техосмотр', 'через 13 дней', '', 'скоро'), ('СРТС', '2 файла', 'ok', 'есть')], veh_jobs_t='Журнал ТО', veh_jobs=[('Замена масла', '84 320 км', '14 апр'), ('Замена фильтра', '84 320 км', '14 апр'), ('Тормозные колодки', '74 100 км', '12 янв')], veh_looks_t='Журнал осмотров', veh_looks=[('12 мая', 'при выдаче · фото 6', 'ok', 'без замечаний'), ('28 апр', 'при возврате · фото 4', '', 'царапина на двери')], veh_fines=[('Превышение скорости', '015 ADM 02', '21 625 ₸', 'Ерлан С.'), ('Парковка', '015 ADM 02', '5 000 ₸', 'оплачен')], veh_lease='Лизинг · ЛЗ-2025-0417', veh_lease_on='обслуживается', veh_pay='Платёж', veh_next='Следующий', veh_left='Остаток', veh_on='На линии', veh_who='Сейчас за рулём', veh_since='с 1 сентября', veh_km_t='Пробег', veh_to='ТО через 790 км', veh_to_t='Наряды', veh_orders=[('Замена масла', '12 сент', 'закрыт'), ('Колодки', 'в работе', 'открыт')], veh_earn='Доход', veh_payback='окупилась за 14 мес', veh_fine_t='Штрафы ПДД', veh_fine='1 штраф · 12 сент', veh_rent_in='Аренда принесла', veh_cost='Ремонты и ТО', drv_checks=['Реестр должников', 'Чёрный список', 'Надёжность'], drv_ok='Можно выдать', rent_kinds=['Посуточно', 'Со сменами', 'Фиксированный срок', 'Под выкуп'], rent_facts=[['9 000 ₸ в день', 'График 6/1', 'Выходной не начисляется'], ['12/12 · два водителя', 'Долг каждого отдельно', 'Ерлан', 'Асан'], ['до 12 октября', 'На неделю или месяц', 'Неделя', 'Месяц'], ['7 200 000 ₸', 'Взнос 1 500 000 ₸', 'Взнос', 'Осталось']], fn_title='Штраф ПДД', fn_offence='Превышение скорости', fn_when='12 сент · 14:20', fn_who='Ищем водителя…', fn_found='Ерлан С. · был за рулём', fn_sum='21 625 ₸', fn_disc='со скидкой 10 812 ₸ · до 27 сент', fn_debt='Добавлен к долгу Ерлана', fn_toast='Штраф привязан к водителю', fn_cam='Камера · пр. Абая', fn_shot='Снимок с камеры',
   all_ints='Все интеграции', price_btn='Узнать цену на демо', was='Было', now='Стало', faq_all='Все вопросы и ответы',
   more_eb='Ещё', other_ints='Другие интеграции', other_feats='Другие возможности Yume Fleet', feat_index='Всё, чем живёт таксопарк',
   crumb_short={'/features/': 'Возможности', '/integrations/': 'Интеграции', '/perehod/': 'Для клиентов Yume Cloud', '/contacts/': 'Контакты', '/kaspi-pay/': 'Kaspi Pay', '/faq/': 'Вопросы и ответы', '/blog/': 'Блог'},
   faq_h1='Вопросы, которые задают до демо', faq_page_lead='Цена, запуск, оплата водителей, штрафы, выкуп и данные. Остальное покажем за 20 минут на вашем парке.', faq_desc='Сколько стоит Yume Fleet, как перейти и что будет с долгами и штрафами.',
   blog_h1='Новости и статьи', blog_lead='Что происходит на рынке такси Казахстана и как парки считают долги, выкуп и штрафы. Пишем коротко и по делу.', blog_desc='Новости рынка такси Казахстана и статьи о том, как таксопарки считают долги, выкуп, штрафы и оплату через Kaspi.', blog_more='Ещё в блоге', blog_all='Все статьи', read='Читать', blog_q='Поиск по статьям', blog_q_ph='Например, штрафы или налоги', blog_none='Ничего не нашлось. Попробуйте другое слово.', blog_every='Все', blog_cats='Рубрики', blog_mat=('материал', 'материала', 'материалов'), months_nom=['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'],
   months=['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'],
   c_wa='WhatsApp, самый быстрый способ', c_wa_sub='Демо, вопросы по продукту и переходу', c_phone='Телефон', c_phone_sub='Пн–Пт 9:00–19:00, Сб 10:00–16:00 по Алматы', c_inst='Instagram', c_inst_sub='Новости продукта и парков', c_yt='YouTube', c_yt_sub='Видео о работе системы', c_sales='Продажи и партнёрство', c_sales_sub='Коммерческие предложения, интеграции, договоры', c_sup='Поддержка парков', c_sup_sub='Вопросы по работе системы', c_office='Офис', c_city='Алматы, Казахстан', c_office_sub='ТОО «Yume.Cloud». Встречи по договорённости, демо по видеосвязи.', c_login='Вход для парков', c_login_sub='Кабинет парка', c_form_h='Записаться на демо', c_form_p='Покажем систему за 20 минут на примере парка вашего размера.', crumbs='Хлебные крошки',
   t404='Страница не найдена', h404='Такой страницы нет', p404='Возможно, ссылка устарела. Вот куда можно пойти дальше.', to_home='На главную',
   ty_eyebrow='Заявка принята', ty_title='Спасибо, заявка у нас', ty_desc='Заявка на демо Yume Fleet принята. Перезвоним в течение 15 минут в рабочее время.',
   ty_lead='Перезвоним в течение 15 минут в рабочее время: будни 9:00–19:00, суббота 10:00–16:00 по Алматы.',
   ty_next='Пока ждёте, посмотрите', ty_items=[('Как всё устроено', 'features/'), ('Оплата через Kaspi', 'kaspi-pay/'), ('Переход с Yume Cloud', 'perehod/')]),
 'kk': dict(home='Басты бет', features='Мүмкіндіктер', faq='Сұрақ-жауап', dd_open='Мүмкіндіктерді ашу', all_features='Барлық мүмкіндіктер', integrations='Интеграциялар', perehod='Yume Cloud клиенттеріне', contacts='Байланыс', blog='Блог', app_alt='Yume Fleet жүргізуші қосымшасы: жалдау қарызы, Kaspi арқылы төлем, жақын төлемдер, ТҚ және сақтандыру', demo='Демоға жазылу', login='Кіру', menu='Негізгі мәзір', burger='Мәзір',
   footer_about='Таксопаркті басқаруға арналған платформа.', product='Өнім', kaspi_pay='Kaspi Pay сілтемесі арқылы төлем', login_sys='Жүйеге кіру', docs='Құжаттар',
   doc_list=['Құпиялылық саясаты', 'Жария оферта', 'Пайдаланушы келісімі', 'Рекурренттік төлемдер', 'Төлемдерді болдырмау және қайтару', 'Төлем тәртібі', 'Аккаунтты жою'], copy='© «Yume.Cloud» ЖШС, 2026', cloud='Көлік емес, мүкәммал жалға бересіз бе? yume.cloud', wa='WhatsApp-қа жазу', top='Жоғарыға',
   f_name='Аты', f_name_ph='Сізге қалай жүгінуге болады', f_phone='Телефон', f_cars='Паркте қанша көлік', f_cars_opts=['10 көлікке дейін', '10–30 көлік', '30–100 көлік', '100+ көлік'], f_city='Қала', f_city_ph='Алматы', f_consent='Жеке деректерімді өңдеуге келісемін,', f_policy='құпиялылық саясатына сәйкес', f_ok='Өтінім жіберілді', f_ok_sub='Жұмыс уақытында 15 минут ішінде қайта қоңырау шаламыз.',
   cta_eyebrow='Демо', cta_list=['Жұмыс уақытында 15 минут ішінде қайта қоңырау шаламыз', 'Сіздің парк көлеміндегі мысалда көрсетеміз', 'Деректерді біз көшіреміз, парк жұмысын жалғастырады'], cta_wa='Немесе WhatsApp-қа жазыңыз', cta_default='Демоға жазылу', cta_lead='Жүйені 20 минутта сіздің парк көлеміндегі мысалда көрсетеміз.',
   more='Толығырақ', step='ҚАДАМ', how='Қалай жұмыс істейді', faq_lead='Қалғанын 20 минуттық демода көрсетеміз.', faq_eyebrow='Сұрақ-жауап', wa_btn='WhatsApp-қа жазу',
   partner='Яндекс Про ресми серіктесі', partner_alt='Яндекс Про', trust=['Тәуліктік және сатып алумен', 'Kaspi Pay біздің комиссиямызсыз', 'eGov арқылы қол қою'], hero_alt='Yume Fleet басты экраны: түсім, жалдаудағы көліктер, қарыздар',
   fl1=('Мерзімі өткен · 3 күн', 'Ерлан С. · Chevrolet Cobalt'), fl2=('Жаңа ЖҚЕ айыппұлы', '348 KBA 02 · жүргізушіге байланды'), fl3=('Kaspi Pay · комиссиясыз', '+ 9 000 ₸ · жалдауға түсті'),
   ledger_head='Жалдаулар · мерзімі өткен', ledger_live='нақты уақытта жаңарады', ledger_cols=['Жүргізуші', 'Көлік', 'Мөлшерлеме', 'Баланс'], ledger_foot='Парк бойынша бүгінгі қарыз',
   drv_cap1='Сілтеме арқылы төлем · қазірдің өзінде', drv_cap2='Жүргізуші қосымшасы', drv_alt1='Kaspi Pay сілтемесі арқылы жалдау төлемі беті', drv_alt2='Yume Fleet жүргізуші қосымшасы', soon='жақында',
   bc_type='Сатып алумен жалдау', bc_price='Сатып алу құны', bc_saved='Жиналды', bc_left='Қалды', bc_next='Келесі төлем', bc_next_v='9 000 ₸ · ертең', bc_steps=['Жарна', 'Сатып алу', 'Сатып алынды'], bc_line='Kaspi · +9 000 ₸ · сатып алуға', bc_toast='9 000 ₸ сатып алуға түсті', bc_setup='Сатып алумен жалдау · 7 200 000 ₸', bc_form='Жаңа сатып алумен жалдау', bc_create='Жалдау құру', bc_fields=['Жүргізуші', 'Көлік', 'Түрі', 'Сатып алу құны', 'Жарна', 'Күндік ставка'], bc_vals=['Ерлан С.', '015 ADM 02', 'Сатып алумен жалдау', '7 200 000 ₸', '1 500 000 ₸', '9 000 ₸'], more_buyout='Сатып алу туралы толығырақ', more_fines='Айыппұлдар туралы толығырақ', fines_alt='ЖҚЕ айыппұл картасы: бұзушылық, сома, көлік және жүргізуші', drv_name='Ерлан С.', drv_iin='ЖСН ···0123', drv_badge='Сенімді', drv_tabs=['Шолу', 'Жалдау', 'Қарыз', 'Депозит', 'Құжаттар'], drv_rent='Ағымдағы жалдау', drv_rent_on='Жалдауда', drv_per_day='/ күн', drv_events_t='Соңғы оқиғалар', drv_events=[('Kaspi төлемі', '−9 000 ₸', 'бүгін'), ('ЖҚЕ айыппұлы', '+21 625 ₸', '12 қыр'), ('Көлік беру', 'Cobalt', '1 қыр')], drv_debt='Қарыз', drv_deposit='Депозит 50 000 ₸', drv_deposit_t='Депозит', drv_journal_t='Журнал', drv_total='Жалпы қарыз', drv_pay_cols=['Операция', 'Қашан', 'Сома'], drv_pay='Төлем қабылдау', drv_parts_t='Қарыз құрамы', drv_parts=[('Жалдау', '18 000 ₸'), ('ЖҚЕ айыппұлдары', '21 625 ₸'), ('Залал', '0 ₸')], drv_pays=[('Жалдау', '2 күн', '+18 000 ₸'), ('Kaspi төлемі', 'бүгін', '−9 000 ₸'), ('ЖҚЕ айыппұлы', '12 қыр', '+21 625 ₸')], drv_docs_t='Құжаттар', drv_docs=[('Жалдау шарты', 'қол қойылған', 'ok'), ('Куәлік', '2028 дейін', 'ok'), ('Беру актісі', '1 қыр', '')], veh_tabs=['Шолу', 'ТҚ және жөндеу', 'Тексеру', 'ЖҚЕ айыппұлдары', 'Лизинг'], veh_rent='Ағымдағы жалдау', veh_profit='Пайда', veh_to_card='Техникалық қызмет', veh_soon='ТҚ жақын', fin_head='Парк борышкерлері', fin_live='бүгін', fin_cols=['Жүргізуші', 'Көлік', 'Мерзімі өткен', 'Қарыз'], fin_rows=[('Ерлан С.', '015 ADM 02', '3 күн', '27 000 ₸'), ('Айбек Т.', '581 MRA 02', '1 күн', '12 000 ₸'), ('Асхат Ж.', '348 KBA 02', 'бүгін', '8 500 ₸')], fin_foot='Парк бойынша қарыз', fin_total='47 500 ₸', fin_toast='9 000 ₸ түсті · 2 күн қалды', fin_notes=['Жаңа күн: Асхатқа 8 500 ₸ есептелді', 'Kaspi: Ерланнан +9 000 ₸', 'Қолма-қол: 8 500 ₸ менеджер белгіледі'], veh_docs_t='Мерзімдер мен құжаттар', veh_docs=[('ОГПО сақтандыру', '12 қарашаға дейін', 'ok', 'жарамды'), ('Техбайқау', '13 күннен кейін', '', 'жақын'), ('СТК', '2 файл', 'ok', 'бар')], veh_jobs_t='ТҚ журналы', veh_jobs=[('Май ауыстыру', '84 320 км', '14 сәуір'), ('Сүзгі ауыстыру', '84 320 км', '14 сәуір'), ('Тежегіш қалыптары', '74 100 км', '12 қаңтар')], veh_looks_t='Тексеру журналы', veh_looks=[('12 мамыр', 'бергенде · фото 6', 'ok', 'ескертусіз'), ('28 сәуір', 'қайтарғанда · фото 4', '', 'есікте сызат')], veh_fines=[('Жылдамдықты асыру', '015 ADM 02', '21 625 ₸', 'Ерлан С.'), ('Тұрақ', '015 ADM 02', '5 000 ₸', 'төленген')], veh_lease='Лизинг · ЛЗ-2025-0417', veh_lease_on='қызметте', veh_pay='Төлем', veh_next='Келесі', veh_left='Қалдық', veh_km_left='км ТҚ-ға дейін', veh_on='Желіде', veh_who='Қазір рульде', veh_since='1 қыркүйектен', veh_km_t='Жүріс', veh_to='ТҚ 790 км кейін', veh_to_t='Нарядтар', veh_orders=[('Май ауыстыру', '12 қыр', 'жабық'), ('Қалыптар', 'жұмыста', 'ашық')], veh_earn='Табыс', veh_payback='14 айда өтелді', veh_fine_t='ЖҚЕ айыппұлдары', veh_fine='1 айыппұл · 12 қыр', veh_rent_in='Жалдау әкелді', veh_cost='Жөндеу мен ТҚ', drv_checks=['Борышкерлер тізілімі', 'Қара тізім', 'Сенімділік'], drv_ok='Берсе болады', rent_kinds=['Күнделікті', 'Ауысыммен', 'Белгіленген мерзім', 'Сатып алумен'], rent_facts=[['9 000 ₸ күніне', 'Кесте 6/1', 'Демалыс есептелмейді'], ['12/12 · екі жүргізуші', 'Қарыз әркімдікі бөлек', 'Ерлан', 'Асан'], ['12 қазанға дейін', 'Аптаға немесе айға', 'Апта', 'Ай'], ['7 200 000 ₸', 'Жарна 1 500 000 ₸', 'Жарна', 'Қалды']], fn_title='ЖҚЕ айыппұлы', fn_offence='Жылдамдықты асыру', fn_when='12 қыр · 14:20', fn_who='Жүргізушіні іздейміз…', fn_found='Ерлан С. · рульде болған', fn_sum='21 625 ₸', fn_disc='жеңілдікпен 10 812 ₸ · 27 қыр дейін', fn_debt='Ерланның қарызына қосылды', fn_toast='Айыппұл жүргізушіге байланды', fn_cam='Камера · Абай даңғылы', fn_shot='Камерадағы сурет',
   all_ints='Барлық интеграциялар', price_btn='Бағаны демода білу', was='Бұрын', now='Қазір', faq_all='Барлық сұрақтар мен жауаптар',
   more_eb='Тағы', other_ints='Басқа интеграциялар', other_feats='Yume Fleet-тің басқа мүмкіндіктері', feat_index='Таксопарк өмір сүретіннің бәрі',
   crumb_short={'/features/': 'Мүмкіндіктер', '/integrations/': 'Интеграциялар', '/perehod/': 'Yume Cloud клиенттеріне', '/contacts/': 'Байланыс', '/kaspi-pay/': 'Kaspi Pay', '/faq/': 'Сұрақ-жауап', '/blog/': 'Блог'},
   faq_h1='Демоға дейін қойылатын сұрақтар', faq_page_lead='Баға, іске қосу, жүргізушілердің төлемі, айыппұлдар, сатып алу және деректер. Қалғанын 20 минутта сіздің паркте көрсетеміз.', faq_desc='Yume Fleet қанша тұрады, қалай көшуге болады және қарыздар мен айыппұлдар не болады.',
   blog_h1='Жаңалықтар мен мақалалар', blog_lead='Қазақстандағы такси нарығында не болып жатыр және парктер қарызды, сатып алуды және айыппұлдарды қалай есептейді. Қысқа әрі нақты жазамыз.', blog_desc='Қазақстандағы такси нарығының жаңалықтары және таксопарктер қарызды, сатып алуды, айыппұлдарды және Kaspi арқылы төлемді қалай есептейтіні туралы мақалалар.', blog_more='Блогта тағы', blog_all='Барлық мақалалар', read='Оқу', blog_q='Мақалалардан іздеу', blog_q_ph='Мысалы, айыппұл немесе салық', blog_none='Ештеңе табылмады. Басқа сөзбен іздеп көріңіз.', blog_every='Барлығы', blog_cats='Айдарлар', blog_mat=('материал', 'материал', 'материал'), months_nom=['Қаңтар', 'Ақпан', 'Наурыз', 'Сәуір', 'Мамыр', 'Маусым', 'Шілде', 'Тамыз', 'Қыркүйек', 'Қазан', 'Қараша', 'Желтоқсан'],
   months=['қаңтар', 'ақпан', 'наурыз', 'сәуір', 'мамыр', 'маусым', 'шілде', 'тамыз', 'қыркүйек', 'қазан', 'қараша', 'желтоқсан'],
   c_wa='WhatsApp, ең жылдам тәсіл', c_wa_sub='Демо, өнім және көшу бойынша сұрақтар', c_phone='Телефон', c_phone_sub='Дс–Жм 9:00–19:00, Сб 10:00–16:00, Алматы уақыты', c_inst='Instagram', c_inst_sub='Өнім және парктер жаңалықтары', c_yt='YouTube', c_yt_sub='Жүйенің жұмысы туралы бейнелер', c_sales='Сату және серіктестік', c_sales_sub='Коммерциялық ұсыныстар, интеграциялар, шарттар', c_sup='Парктерді қолдау', c_sup_sub='Жүйенің жұмысы бойынша сұрақтар', c_office='Кеңсе', c_city='Алматы, Қазақстан', c_office_sub='«Yume.Cloud» ЖШС. Кездесулер келісім бойынша, демо бейнебайланыс арқылы.', c_login='Парктер үшін кіру', c_login_sub='Парк кабинеті', c_form_h='Демоға жазылу', c_form_p='Жүйені 20 минутта сіздің парк көлеміндегі мысалда көрсетеміз.', crumbs='Нан үгінділері',
   t404='Бет табылмады', h404='Мұндай бет жоқ', p404='Сілтеме ескірген болуы мүмкін. Әрі қарай қайда баруға болады.', to_home='Басты бетке',
   ty_eyebrow='Өтінім қабылданды', ty_title='Рақмет, өтінім бізде', ty_desc='Yume Fleet демосына өтінім қабылданды. Жұмыс уақытында 15 минут ішінде қайта қоңырау шаламыз.',
   ty_lead='Жұмыс уақытында 15 минут ішінде қайта қоңырау шаламыз: жұмыс күндері 9:00–19:00, сенбі 10:00–16:00 Алматы уақытымен.',
   ty_next='Күтіп тұрғанда қараңыз', ty_items=[('Бәрі қалай құрылған', 'features/'), ('Kaspi арқылы төлем', 'kaspi-pay/'), ('Yume Cloud-тан көшу', 'perehod/')]),
}
NAV_KK = {'/features/rentals/': ('Жалдау карточкасы', 'Тәуліктік, мерзім, төлем кестесі'), '/features/buyout/': ('Сатып алумен жалдау', 'Жарна, барысы, қалдық'), '/features/shifts/': ('Ауысымдар', 'Бір көлікте екі жүргізуші'), '/features/drivers/': ('Жүргізушілер', 'Қарыз, депозит, құжаттар'), '/features/check/': ('Жүргізушіні тексеру', 'Тізілім, қара тізім, сенімділік'), '/features/vehicles/': ('Көліктер', 'ТҚ, жөндеу, қойма, өтелімділік'), '/features/finance/': ('Ақша мен қарыздар', 'Есептеулер, төлемдер, өтеу'), '/features/fines/': ('ЖҚЕ айыппұлдары мен залал', 'Хаттама, жеңілдік, бөліп төлеу'), '/features/documents/': ('Құжаттар мен қол қою', 'Шарттар, актілер, eGov және SMS'), '/features/investors/': ('Субжалдау және лизинг', 'Инвесторлар, үлестер, кредиттер'), '/features/analytics/': ('Аналитика', 'P&L, cash flow, өтелімділік'), '/features/leads/': ('WhatsApp және воронка', 'Жүргізуші өтінімдері жалдауға дейін'), '/features/settings/': ('Икемді баптаулар', 'Ережелер, рөлдер, бірнеше парк')}
def T(k): return UI[L][k]
def nav_feats():
    return [(p, NAV_KK[p][0] if L == 'kk' else n, NAV_KK[p][1] if L == 'kk' else s, i) for p, n, s, i in NAV_FEATURES]
SITE = 'https://www.yumefleet.com'
PHONE = '+7 705 155 25 24'
WA = 'https://wa.me/77051552524'
LOGIN = 'https://yumefleet.com/login'
INST = 'https://www.instagram.com/yumefleet/'
YT = 'https://www.youtube.com/@yumecloud'
LEAD = 'https://yumefleet.com/api/lead/'

# ------------------------------------------------------------------ разбор markdown
TAGS = {'НОВОЕ': ('new', 'новое'), 'ЛУЧШЕ': ('better', 'лучше'), 'СКОРО': ('soon', 'скоро')}
TAGS_KK = {'new': 'жаңа', 'better': 'жақсырақ', 'soon': 'жақында'}
def loc_tag(h):
    """Подпись бейджа на языке страницы (tag_html считается один раз при парсинге)."""
    return re.sub(r'(tag tag--(\w+)">)[^<]+<', lambda m: m.group(1) + TAGS_KK.get(m.group(2), m.group(0)) + '<', h) if L == 'kk' else h
KEEP_TAGS = False  # бейджи «новое»/«лучше» показываем только на /perehod/, где сравниваем с Yume Cloud

def inline(t, R=''):
    """**жирный** → <strong>, [ТЕГ] → бейдж, [текст](/путь/) → ссылка, [?] убираем."""
    t = html.escape(t, quote=False).replace("&lt;br&gt;", "<br>")
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\s*\[\?\]', '', t)
    def tag(m):
        k = m.group(1)
        if k in TAGS:
            if k != 'СКОРО' and not KEEP_TAGS: return ''
            c, l = TAGS[k]; l = TAGS_KK[c] if L == 'kk' else l; return f' <em class="tag tag--{c}">{l}</em>'
        return ''
    t = re.sub(r'\s*\[([А-ЯЁ]+)\]', tag, t)
    t = re.sub(r'\[([^\]]+)\]\((/[^)]+)\)', lambda m: f'<a href="{href(m.group(2), R)}">{m.group(1)}</a>', t)
    return t.strip()

def inline_tags(t):
    """Бейдж как есть, без учёта страницы (используется при разборе)."""
    global KEEP_TAGS
    prev, KEEP_TAGS = KEEP_TAGS, True
    try: return inline(t)
    finally: KEEP_TAGS = prev

def badge(it):
    """Бейдж элемента для текущей страницы: «скоро» везде, «новое»/«лучше» только на /perehod/."""
    t = it.get('tag_html', '') if isinstance(it, dict) else (it or '')
    return loc_tag(t) if (KEEP_TAGS or 'tag--soon' in t) else ''

def strip_md(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'\s*\[[^\]]+\]', '', t)
    t = t.replace('<br>', ' ')
    return t.strip()

def tags_of(t):
    return [TAGS[k] for k in re.findall(r'\[([А-ЯЁ]+)\]', t) if k in TAGS]

def parse_item(line):
    """- **Name** [ТЕГ] (→ /link/): text   |   - **Name** text (steps)   |   - «quote» — who"""
    m = re.match(r'-\s+\*\*(.+?)\*\*\s*(\[[^\]]+\])?\s*(?:\(→\s*([^)]+)\))?\s*:?\s*(.*)$', line)
    if m:
        name, tag, link, text = m.groups()
        return dict(name=name.strip(), tags=tags_of(tag or ''), link=(link or '').strip(), text=text.strip(), tag_html=inline_tags(tag or ''))
    m = re.match(r'-\s+«(.+?)»\s*—\s*(.+)$', line)
    if m:
        who = [x.strip() for x in m.group(2).split(',')]
        return dict(quote=m.group(1), who=who[0], co=who[1] if len(who) > 1 else '', seg=who[2] if len(who) > 2 else '')
    m = re.match(r'-\s+Было:\s*(.+?)\s*→\s*Стало:\s*(.+)$', line)
    if m:
        return dict(was=m.group(1), now=m.group(2))
    m = re.match(r'-\s+✓\s*(.+)$', line)
    if m:
        return dict(check=m.group(1))
    return dict(text=line[1:].strip())

def parse(src=None):
    pages = []
    cur = None; sec = None
    for raw in (src or SRC).split('\n'):
        line = raw.rstrip()
        if line.startswith('## Страница '):
            m = re.match(r'## Страница (\S+) — (.+)$', line)
            cur = dict(path=m.group(1), title=m.group(2).strip(), sections=[]); pages.append(cur); sec = None; continue
        if cur is None: continue
        if line.startswith('### '):
            m = re.match(r'### \[(\w+)\]\s*(.*)$', line)
            sec = dict(type=m.group(1), title=m.group(2).strip(), eyebrow='', paras=[], items=[], subitems=[], button='')
            cur['sections'].append(sec); continue
        if sec is None or not line.strip() or line.startswith('---') or line.startswith('>'): continue
        if line.startswith('Надзаголовок:'):
            sec['eyebrow'] = line.split(':', 1)[1].strip(); continue
        if line.startswith('Кнопка:'):
            sec['button'] = line.split(':', 1)[1].strip(); continue
        if line.startswith('  - ✓'):
            if sec['items']: sec['items'][-1].setdefault('checks', []).append(line.strip()[1:].strip().lstrip('✓').strip())
            continue
        if line.startswith('- '):
            sec['items'].append(parse_item(line)); continue
        sec['paras'].append(line.strip())
    return pages

PAGES = parse()
BY_PATH = {p['path']: p for p in PAGES}
PAGES_KK = parse(SRC_KK)
BY_PATH_KK = {p['path']: p for p in PAGES_KK}

NAV_FEATURES = [
 ('/features/rentals/', 'Карточка аренды', 'Посуточно, срок, график оплат', 'i-cal'),
 ('/features/buyout/', 'Аренда под выкуп', 'Взнос, ход выкупа, остаток', 'i-car'),
 ('/features/shifts/', 'Смены и сменщики', 'Два водителя на машине', 'i-user'),
 ('/features/drivers/', 'Водители', 'Долг, депозит, документы', 'i-user'),
 ('/features/vehicles/', 'Машины', 'ТО, ремонты, склад, окупаемость', 'i-wrench'),
 ('/features/finance/', 'Деньги и долги', 'Начисления, оплаты, погашение', 'i-wallet'),
 ('/features/fines/', 'Штрафы ПДД', 'Протокол, скидка, долг водителя', 'i-alert'),
 ('/features/documents/', 'Документы и подпись', 'Договоры, акты, eGov и SMS', 'i-doc'),
 ('/features/investors/', 'Субаренда и лизинг', 'Инвесторы, доли, кредиты', 'i-link'),
 ('/features/analytics/', 'Аналитика', 'P&L, cash flow, окупаемость', 'i-chart'),
 ('/features/leads/', 'WhatsApp и воронка', 'Заявки водителей до аренды', 'i-wa'),
 ('/features/settings/', 'Гибкие настройки', 'Правила, роли, несколько парков', 'i-cog'),
]
# в списке «все возможности», но не в меню
LIST_FEATURES = NAV_FEATURES + [('/features/check/', 'Проверка водителя', 'Реестр, чёрный список, надёжность', 'i-shield')]
NAV_INTS = [
 ('/yandex/', 'Яндекс Про', 'Официальный партнёр, автосписание аренды', 'Ресми серіктес, жалдауды автоматты есептен шығару', 'assets/img/int/yandexpro.svg'),
 ('/kaspi-pay/', 'Kaspi Pay', 'Оплата по ссылке, без нашей комиссии', 'Сілтеме арқылы төлем, комиссиясыз', 'assets/img/int/kaspi.png'),
 ('/integrations/egov/', 'eGov mobile', 'Подписание договоров и актов', 'Шарттар мен актілерге қол қою', 'assets/img/int/egov.png'),
 ('/integrations/erap/', 'Штрафы ПДД', 'Постановления с протоколом', 'Хаттамасы бар қаулылар', 'assets/img/int/erap.svg'),
 ('/integrations/debtors/', 'Реестр должников', 'Проверка водителя до выдачи', 'Көлік берер алдында тексеру', 'assets/img/int/iin.svg'),
 ('/integrations/blacklist/', 'Чёрный список парков', 'Общая база проблемных водителей', 'Проблемалы жүргізушілердің базасы', 'assets/logo/tile-dark-yellow-mark.svg'),
 ('/integrations/wazzup/', 'WhatsApp через Wazzup', 'Переписка и заявки в системе', 'Жүйедегі хат алмасу мен өтінімдер', 'assets/img/int/wazzup.png'),
 ('/integrations/wialon/', 'GPS', 'Wialon, ГЛОНАССSoft, Globars и другие сервисы', 'Wialon, ГЛОНАССSoft, Globars және басқа сервистер', 'assets/img/int/wialon.png'),
 ('/integrations/ai/', 'ИИ-ассистент', 'Ответы по арендам и деньгам парка', 'Жалдау мен парк ақшасы бойынша жауаптар', 'assets/img/int/ai.svg'),
]
NAV_INT_KK = {'Штрафы ПДД': 'ЖҚЕ айыппұлдары', 'Реестр должников': 'Борышкерлер тізілімі', 'Чёрный список парков': 'Парктердің қара тізімі',
              'WhatsApp через Wazzup': 'Wazzup арқылы WhatsApp', 'ИИ-ассистент': 'ЖИ-ассистент'}
def nav_ints():
    return [(p, (NAV_INT_KK.get(n, n) if L == 'kk' else n), (sk if L == 'kk' else sr), logo) for p, n, sr, sk, logo in NAV_INTS]

ICON_BY_PATH = {p: i for p, _, _, i in LIST_FEATURES}
ICON_BY_NAME = {
    'Посуточная аренда': 'i-cal', 'Фиксированный срок': 'i-flag',
    'Начисления по дням': 'i-cal', 'Долг в днях': 'i-alert', 'Приём оплаты': 'i-wallet',
    'История не переписывается': 'i-doc', 'Точные начисления': 'i-check', 'Сводка для владельца': 'i-chart',
    'Карточки стали рабочей зоной': 'i-doc', 'Долг по дням': 'i-cal', 'Стабильная работа': 'i-shield',
    'Главная': 'i-chart', 'Окупаемость машин': 'i-car', 'Загрузка': 'i-pin', 'Выгрузка': 'i-upload',
}
ICON_BY_PATH.update({'/kaspi-pay/': 'i-link'})
# ширина/высота картинок в первом экране раздела — против скачка вёрстки
IMG_WH = {'img/gen/INT-egov.webp': (1500, 750), 'img/gen/INT-erap.webp': (1500, 750), 'img/gen/INT-debtors.webp': (1500, 750), 'img/gen/INT-blacklist.webp': (1500, 750), 'img/gen/INT-wazzup.webp': (1500, 750), 'img/gen/INT-wialon.webp': (1500, 750), 'img/gen/INT-ai.webp': (1500, 750), 'cards/rent.webp': (1483, 1080), 'cards/rent-debt.webp': (1098, 1080), 'cards/drivers.webp': (1135, 1080),
          'cards/finance.webp': (1167, 1080), 'cards/waybills.webp': (1201, 1080), 'cards/sublease.webp': (1183, 1080),
          'cards/payment.webp': (1221, 1080), 'cards/analytics.webp': (1102, 1080), 'cards/settings.webp': (1295, 1080)}

FEATURE_IMG = {'/features/check/': ('screens/driver-card.webp', 'Проверка водителя до выдачи машины'), '/features/rentals/': ('cards/rent-debt.webp', 'Карточка аренды: стоимость, долг и просрочка'), '/features/buyout/': ('img/gen/F4.webp', 'Аренда под выкуп: машина, взнос и ключи'), '/features/shifts/': ('cards/rent.webp', 'Карточка аренды: машина, водитель и сроки'), '/features/drivers/': ('screens/driver-card.webp', 'Карточка водителя в Yume Fleet'), '/features/vehicles/': ('screens/vehicle-card.webp', 'Карточка машины в Yume Fleet'), '/features/finance/': ('cards/finance.webp', 'Карточка финансов парка: поступления, расходы, отчёты'), '/features/fines/': ('img/gen/F5.webp', 'Штраф ПДД: камера, протокол и срок скидки'), '/features/documents/': ('cards/waybills.webp', 'Карточка путевых листов: выпуск, пробег и история'), '/features/investors/': ('cards/sublease.webp', 'Карточка субаренды: передача авто, договоры и доходы'), '/features/analytics/': ('cards/analytics.webp', 'Карточка аналитики: выручка, утилизация и долг парка'), '/features/leads/': ('cards/drivers.webp', 'Карточка водителей: документы, допуски и график'), '/features/settings/': ('cards/settings.webp', 'Карточка настроек парка: параметры, правила и интеграции'), '/kaspi-pay/': ('img/gen/F3.webp', 'Водитель платит за аренду с телефона'), '/integrations/': ('cards/payment.webp', 'Карточка платежа: сумма, дата и закрытая аренда'), '/perehod/': ('img/gen/F6.webp', 'Переход с Yume Cloud на Yume Fleet'), '/integrations/egov/': ('img/gen/INT-egov.webp', 'Подписание договора через eGov mobile'), '/integrations/erap/': ('img/gen/INT-erap.webp', 'Штраф ПДД привязывается к водителю'), '/integrations/debtors/': ('img/gen/INT-debtors.webp', 'Проверка водителя по реестру должников'), '/integrations/blacklist/': ('img/gen/INT-blacklist.webp', 'Общий чёрный список парков'), '/integrations/wazzup/': ('img/gen/INT-wazzup.webp', 'Заявки из WhatsApp попадают в воронку'), '/integrations/wialon/': ('img/gen/INT-wialon.webp', 'Местоположение и пробег машины через GPS-сервис'), '/integrations/ai/': ('img/gen/INT-ai.webp', 'ИИ-ассистент отвечает по данным парка'), '/features/': ('img/gen/F1.webp', 'Таксопарк на платформе Yume Fleet')}
INT_LOGO = {'Kaspi Pay': 'assets/img/int/kaspi.png', 'eGov mobile': 'assets/img/int/egov.png',
            'Штрафы ПДД': 'assets/img/int/erap.svg', 'Реестр должников': 'assets/img/int/iin.svg',
            'GPS Wialon': 'assets/img/int/wialon.png', 'Wialon': 'assets/img/int/wialon.png', 'ГЛОНАССSoft': 'assets/img/int/glonasssoft.svg', 'Globars': 'assets/img/int/globars.png', 'KazToll': 'assets/img/int/kaztoll.png', 'КазАвтоЖол': 'assets/img/int/kaztoll.png', 'ҚазАвтоЖол': 'assets/img/int/kaztoll.png', 'БАКАД': 'assets/img/int/bakad.svg', 'Wazzup': 'assets/img/int/wazzup.png', 'WhatsApp через Wazzup': 'assets/img/int/wazzup.png',
            'Яндекс Про': 'assets/img/int/yandexpro.svg', 'Чёрный список парков': 'assets/logo/tile-dark-yellow-mark.svg', 'ИИ-ассистент': 'assets/img/int/ai.svg',
            'Приложение водителя': 'assets/img/int/app.svg',
            'ЖҚЕ айыппұлдары': 'assets/img/int/erap.svg', 'Борышкерлер тізілімі': 'assets/img/int/iin.svg',
            'Парктердің қара тізімі': 'assets/logo/tile-dark-yellow-mark.svg', 'ЖИ-ассистент': 'assets/img/int/ai.svg'}

# ------------------------------------------------------------------ каркас
SPRITE = open(os.path.join(ROOT, 'content', 'sprite.svg'), encoding='utf-8').read()

def rel(path):
    depth = path.strip('/').count('/') + (1 if path.strip('/') else 0)
    return '../' * depth if depth else './'

KK_RU_PATHS = {p['path'].replace('/kk', '', 1) for p in PAGES_KK} | {'/faq/', '/blog/', '/spasibo/'}
def kk_has(path):
    """Есть ли казахская версия у русского пути."""
    return path in KK_RU_PATHS or path.startswith('/blog/')
def href(path, R, raw=False):
    if path.startswith('http') or path.startswith('#') or path.startswith('mailto') or path.startswith('tel'): return path
    if L == 'kk' and not raw and not path.startswith('/kk') and kk_has(path): path = '/kk' + path
    return R + path.lstrip('/') if path != '/' else R
def ru_path(path):
    return path.replace('/kk', '', 1) if path.startswith('/kk') else path

def nav(R, path):
    dd = ''.join(f'<a class="dd__i" href="{href(p, R)}"><svg><use href="#{i}"/></svg><div><b>{n}</b><small>{s}</small></div></a>' for p, n, s, i in nav_feats())
    ddi = ''.join(f'<a class="dd__i" href="{href(p, R)}"><i class="dd__logo"><img src="{R}{logo}" alt="" width="28" height="28" loading="lazy"></i><div><b>{n}</b><small>{s}</small></div></a>' for p, n, s, logo in nav_ints())
    act = lambda p: ' class="is-cur"' if p == path else ''
    home_href = href('/kk/', R) if L == 'kk' else R
    alt = ru_path(path) if L == 'kk' else ('/kk' + path if kk_has(path) else None)
    lang = f'<a class="nav__lang" href="{href(alt, R, raw=True)}" hreflang="{"ru" if L == "kk" else "kk"}" lang="{"ru" if L == "kk" else "kk"}">{"RU" if L == "kk" else "KZ"}</a>' if alt else ''
    contacts_href = href('/kk/contacts/' if L == 'kk' else '/contacts/', R)
    return f'''<header class="nav">
  <div class="wrap">
    <a class="logo" href="{home_href}"><i><svg><use href="#mark"/></svg></i><span><b>yume</b><em>fleet</em></span></a>
    <nav aria-label="{T("menu")}">
      <ul class="nav__menu">
        <li><a href="{home_href}"{act('/kk/' if L == 'kk' else '/')}>{T("home")}</a></li>
        <li class="has-dd"><a href="{href('/features/', R)}"{act('/features/')}>{T("features")} <svg><use href="#i-chev"/></svg></a><button class="dd__tgl" aria-label="{T("dd_open")}"><svg><use href="#i-chev"/></svg></button><div class="dd"><div class="dd__panel"><div class="dd__grid">{dd}</div><a class="dd__all" href="{href('/features/', R)}">{T("all_features")} <svg><use href="#i-arrow"/></svg></a></div></div></li>
        <li class="has-dd"><a href="{href("/integrations/", R)}"{act('/integrations/')}>{T("integrations")} <svg><use href="#i-chev"/></svg></a><button class="dd__tgl" aria-label="{T('integrations')}"><svg><use href="#i-chev"/></svg></button><div class="dd"><div class="dd__panel"><div class="dd__grid">{ddi}</div><a class="dd__all" href="{href('/integrations/', R)}">{T('all_ints')} <svg><use href="#i-arrow"/></svg></a></div></div></li>
        <li><a href="{href('/blog/', R)}"{act('/blog/')}>{T("blog")}</a></li>
        <li><a href="{contacts_href}"{act('/kk/contacts/' if L == 'kk' else '/contacts/')}>{T("contacts")}</a></li>
        <li><a class="nav__login-m" href="{LOGIN}">{T("login")}</a></li>
        <li><a class="nav__cta-m" href="#demo">{T("demo")}</a></li>
      </ul>
    </nav>
    <div class="nav__actions">
      {lang}<a class="nav__login" href="{LOGIN}">{T("login")}</a>
      <a class="btn btn--sm btn--yellow" href="#demo">{T("demo")}</a>
      <button class="nav__burger" aria-label="{T("burger")}"><span></span></button>
    </div>
  </div>
</header>'''

def footer(R, short=False):
    """Десктоп: полный футер с колонками. Мобилка (css): логотип, подпись, © и «Документы».
    short (fleetshort): без «Возможностей» и «Продукта» – только контакты и документы."""
    feats = ''.join(f'<li><a href="{href(p, R)}">{n}</a></li>' for p, n, _, _ in nav_feats()[:6])
    D = T("doc_list"); docs_urls = ['/legal/privacy/', '/legal/oferta/', '/legal/terms/', '/legal/recurring/', '/legal/refund/', '/legal/payment/', '/delete-account/']
    docs = ''.join(f'<li><a href="{href(u, R)}">{n}</a></li>' for n, u in zip(D, docs_urls))
    contacts_href = href('/kk/contacts/' if L == 'kk' else '/contacts/', R)
    cols = '' if short else f'''
      <div><h4>{T("features")}</h4><ul>{feats}<li><a href="{href('/features/', R)}">{T("all_features")}</a></li></ul></div>
      <div><h4>{T("product")}</h4><ul><li><a href="{href("/integrations/", R)}">{T("integrations")}</a></li><li><a href="{href("/perehod/", R)}">{T("perehod")}</a></li><li><a href="{href('/blog/', R)}">{T("blog")}</a></li><li><a href="{contacts_href}">{T("contacts")}</a></li><li><a href="{LOGIN}" rel="noopener">{T("login_sys")}</a></li></ul></div>'''
    return f'''<footer class="footer{' footer--short' if short else ''}">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="logo logo--dark" href="{R}"><i><svg><use href="#mark"/></svg></i><span><b>yume</b><em>fleet</em></span></a>
        <p>{T("footer_about")}</p>
        <a href="tel:+77051552524">{PHONE}</a>
        <a href="{WA}" rel="noopener">WhatsApp</a>
      </div>{cols}
      <div><h4>{T("docs")}</h4><ul>{docs}</ul></div>
    </div>
    <div class="footer__bot">
      <div class="legal"><span>{T("copy")}</span><a class="footer__docs-m" href="{href('/legal/', R)}">{T("docs")}</a><a href="{INST}" rel="noopener">Instagram</a><a href="{YT}" rel="noopener">YouTube</a></div>
    </div>
  </div>
</footer>
<a class="wa-fab" href="{WA}" rel="noopener" aria-label="{T("wa")}"><svg><use href="#i-wa"/></svg><span>{T("wa")}</span></a>
<button class="to-top" aria-label="{T("top")}"><svg><use href="#i-up"/></svg></button>
'''

def form(R):
    opts = ''.join(f'<option>{o}</option>' for o in T("f_cars_opts"))
    return f'''<form class="form" data-reveal="right" data-endpoint="{LEAD}" data-done="{R}{'kk/spasibo/' if L == 'kk' else 'spasibo/'}" novalidate>
      <div class="field"><label for="name">{T("f_name")}</label><input id="name" name="name" placeholder="{T("f_name_ph")}" required autocomplete="name"></div>
      <div class="field"><label for="phone">{T("f_phone")}</label><input id="phone" name="phone" type="tel" placeholder="+7 777 000 00 00" required autocomplete="tel" inputmode="tel"></div>
      <div class="form__row">
        <div class="field"><label for="cars">{T("f_cars")}</label><select id="cars" name="cars">{opts}</select></div>
        <div class="field"><label for="city">{T("f_city")}</label><input id="city" name="city" placeholder="{T("f_city_ph")}" autocomplete="address-level2"></div>
      </div>
      <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
      <button class="btn btn--lg" type="submit">{T("demo")}</button>
      <label class="consent"><input type="checkbox" checked required> {T("f_consent")} <a href="{href('/legal/privacy/', R)}" style="text-decoration:underline">{T("f_policy")}</a></label>
      <div class="form__ok"><div><i><svg><use href="#i-check"/></svg></i><h3>{T("f_ok")}</h3><p style="color:var(--muted);margin-top:8px">{T("f_ok_sub")}</p></div></div>
    </form>'''

def cta(sec, R):
    title = strip_md(sec['title']) or T("cta_default")
    lead = inline(' '.join(sec['paras'])) or T("cta_lead")
    lis = ''.join(f'<li><svg><use href="#i-check"/></svg>{x}</li>' for x in T("cta_list"))
    return f'''<section class="section section--yellow cta" id="demo">
  <div class="wrap">
    <div data-reveal="left">
      <p class="eyebrow" style="color:var(--ink)">{T("cta_eyebrow")}</p>
      <h2>{html.escape(title)}</h2>
      <p class="lead" style="margin-top:18px;color:var(--ink);opacity:.8">{lead}</p>
      <ul class="cta__list">{lis}</ul>
      <a class="cta__wa" href="{WA}" rel="noopener"><svg><use href="#i-wa"/></svg> {T("cta_wa")}: {PHONE}</a>
    </div>
    {form(R)}
  </div>
</section>'''

def ld(p, body):
    import json
    org = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Yume Fleet', 'legalName': 'ТОО «Yume.Cloud»', 'url': SITE + '/', 'logo': SITE + '/assets/logo/tile.svg', 'telephone': '+77051552524', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Алматы', 'addressCountry': 'KZ'}, 'sameAs': [INST, YT]}
    blocks = [org]
    crumbs = re.findall(r'<nav class="crumbs"[^>]*>(.*?)</nav>', body, re.S)
    if crumbs:
        items = re.findall(r'<a href="([^"]+)">([^<]+)</a>|<b>([^<]+)</b>', crumbs[0])
        lst = []; pos = 1
        for h, n, b in items:
            lst.append({'@type': 'ListItem', 'position': pos, 'name': n or b, 'item': (SITE + p['path']) if b else (SITE + '/' + h.replace('../', '').replace('./', ''))}); pos += 1
        blocks.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': lst})
    qs = re.findall(r'<div class="q(?: is-open)?"><button>(.*?)<i></i></button><div class="q__a"><div><p>(.*?)</p>', body, re.S)
    st = lambda x: re.sub(r'<[^>]+>', '', x).strip()
    if qs: blocks.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': st(q), 'acceptedAnswer': {'@type': 'Answer', 'text': st(a)}} for q, a in qs]})
    if p['path'] in ('/', '/kk/'):
        blocks.append({'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'Yume Fleet', 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'description': 'Платформа для управления таксопарком: аренда посуточно и под выкуп, долги, Kaspi Pay, штрафы ПДД, подписание через eGov.', 'url': SITE + '/', 'publisher': {'@type': 'Organization', 'name': 'Yume Fleet'}, 'offers': {'@type': 'Offer', 'priceCurrency': 'KZT', 'description': 'Цена по запросу, подписка за каждую машину'}})
    return ''.join('<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + '</script>\n' for b in blocks)

def analytics():
    if not GA_ID and not FB_PIXEL and not YM_ID: return ''
    ga = f"var g=document.createElement('script');g.async=true;g.src='https://www.googletagmanager.com/gtag/js?id={GA_ID}';document.head.appendChild(g);gtag('js',new Date());gtag('config','{GA_ID}');" if GA_ID else ''
    fb = f"var f=document.createElement('script');f.async=true;f.src='https://connect.facebook.net/en_US/fbevents.js';document.head.appendChild(f);fbq('init','{FB_PIXEL}');fbq('track','PageView');" if FB_PIXEL else ''
    ym = f"var y=document.createElement('script');y.async=true;y.src='https://mc.yandex.ru/metrika/tag.js?id={YM_ID}';document.head.appendChild(y);" if YM_ID else ''
    ymq = f"window.ym=window.ym||function(){{(ym.a=ym.a||[]).push(arguments)}};ym.l=1*new Date();ym({YM_ID},'init',{{ssr:true,webvisor:true,clickmap:true,ecommerce:'dataLayer',referrer:document.referrer,url:location.href,accurateTrackBounce:true,trackLinks:true}});" if YM_ID else ''
    return ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
            "!function(f,b){if(f.fbq)return;var n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[]}(window,document);" + ymq +
            "(function(){var done=false;function load(){if(done)return;done=true;" + ga + fb + ym + "}"
            "['scroll','pointerdown','keydown','touchstart'].forEach(function(e){addEventListener(e,load,{once:true,passive:true})});setTimeout(load,4000);})();</script>\n")

_SCENE_NS = {}
exec(open(os.path.join(ROOT, 'content', 'scenes.kk.py'), encoding='utf-8').read(), _SCENE_NS)
SCENE_KK = _SCENE_NS['SCENE_KK']
def kk_scenes(body):
    """Казахские подписи в сценах: текстовые узлы и alt/title/aria-label/placeholder с точным совпадением по словарю."""
    if L != 'kk': return body
    def node(m):
        t = m.group(1); k = t.strip()
        if k in SCENE_KK: return '>' + t.replace(k, SCENE_KK[k]) + '<'
        return m.group(0)
    body = re.sub(r'>([^<>]+)<', node, body)
    def attr(m):
        k = m.group(2)
        return f'{m.group(1)}="{SCENE_KK.get(k, k)}"'
    return re.sub(r'\b(alt|title|aria-label|placeholder)="([^"]*)"', attr, body)

def page(p, body, R, desc, noindex=False, minimal=False):
    body = kk_scenes(body)
    title = html.escape(p['title'])
    nav_html = fs_nav(R) if minimal else nav(R, p['path'])
    if 'id="demo"' not in body:
        # своей формы на странице нет (404) — ведём на форму главной
        nav_html = nav_html.replace('href="#demo"', f'href="{R}#demo"')
    if not title.startswith('Yume Fleet'): title += ' — Yume Fleet'
    canon = SITE + p['path']
    alt = True if L == 'kk' else kk_has(p['path'])
    ru = ru_path(p['path'])
    hreflang = f'<link rel="alternate" hreflang="ru" href="{SITE}{ru}">\n<link rel="alternate" hreflang="kk" href="{SITE}/kk{ru}">\n<link rel="alternate" hreflang="x-default" href="{SITE}{ru}">\n' if alt else ''
    preload = f'<link rel="preload" as="image" media="(min-width: 761px)" href="{R}assets/img/hero-tablet.webp" imagesrcset="{R}assets/img/hero-tablet-960.webp 960w, {R}assets/img/hero-tablet.webp 1536w" imagesizes="(max-width: 1000px) 100vw, 920px">\n<link rel="preload" as="image" media="(max-width: 760px)" href="{R}assets/img/hero-phone.webp">\n' if p['path'] in ('/', '/kk/', '/fleetshort/') else ''
    extra_css = f'<link rel="stylesheet" href="{R}css/fleetshort.css?v={FS_CSS_V}">\n' if minimal else ''
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
{'<meta name="robots" content="noindex, follow">' + chr(10) if noindex else ''}{hreflang}{preload}
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/og-1105.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}assets/logo/favicon.svg" type="image/svg+xml">
<link rel="preload" as="font" type="font/woff2" href="{R}assets/fonts/geist-800-cyrillic.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="{R}assets/fonts/geist-400-cyrillic.woff2" crossorigin>
<style>{FONTS_CSS.replace('url(', 'url(' + R + 'assets/fonts/')}</style>
<link rel="stylesheet" href="{R}css/styles.css?v={CSS_V}">
{extra_css}{ld(p, body)}{analytics()}</head>
<body>

{SPRITE}

{nav_html}

{body}

{fs_footer(R) if minimal else footer(R)}

<script src="{R}js/main.js?v={JS_V}" defer></script>
</body>
</html>
'''

# ------------------------------------------------------------------ блоки
PAGE_EB = ''  # надзаголовок страницы: подставляется секциям без своего, чтобы бейдж был у каждого заголовка

def eyebrow(sec, default=''):
    e = sec['eyebrow'] or default
    if not e or not re.sub(r'<[^>]+>', '', inline(e)).strip():
        e = PAGE_EB
    if not e: return ''
    return f'<p class="eyebrow">{inline(e)}</p>'

def head(sec, default_eyebrow='', center=False):
    lead = ''.join(f'<p class="lead" data-reveal style="--d:.1s">{inline(x)}</p>' for x in sec['paras'][:1])
    lead_c = ''.join(f'<p class="lead">{inline(x)}</p>' for x in sec['paras'][:1])
    if center:
        return f'<div class="sec-head sec-head--center" data-reveal><div>{eyebrow(sec, default_eyebrow)}<h2>{inline(sec["title"])}</h2>{lead_c}</div></div>'
    return f'<div class="sec-head"><div data-reveal>{eyebrow(sec, default_eyebrow)}<h2>{inline(sec["title"])}</h2></div>{lead}</div>'

def scrollm(block):
    """На мобилке ряд карточек листается горизонтально (css .scroll-m)."""
    return re.sub(r'^<div class="([^"]+)"', r'<div class="\1 scroll-m"', block, count=1)

def cards(sec, R, cols=None):
    items = sec['items']; n = len(items)
    if cols is None and strip_md(sec.get('title', '')) == 'Как считаются деньги':
        cols = 3
    cls = 'cards cards--%d' % (cols or (4 if n % 4 == 0 or n > 9 else 3 if n % 3 == 0 else 2 if n == 2 else 4 if n in (7, 5) else 3))
    out = ''
    any_icon = any(ICON_BY_PATH.get(i.get('link', '')) for i in items)
    any_tag = any(badge(i) for i in items)
    top_cls = 'card__top' if any_icon else 'card__top card__top--slim'
    for it in items:
        link = it.get('link', '')
        icon = ICON_BY_PATH.get(link, '') or ICON_BY_NAME.get(strip_md(it['name']), '')
        ic = f'<i class="card__i"><svg><use href="#{icon}"/></svg></i>' if icon else ''
        tag = badge(it)
        title = inline(it["name"])
        if ic:
            top = f'<div class="{top_cls}">{ic}{tag}</div>'
            heading = f'<h3>{title}</h3>'
        else:
            top = ''
            heading = f'<h3>{title}{tag}</h3>'
        body = f'{top}{heading}<p>{inline(it.get("text", ""))}</p>'
        if link:
            out += f'<a class="card card--link" href="{href(link, R)}" data-reveal>{body}<span class="link">{T("more")} <svg><use href="#i-arrow"/></svg></span></a>'
        else:
            out += f'<article class="card" data-reveal>{body}</article>'
    return f'<div class="{cls}">{out}</div>'

def ints(sec, R):
    out = ''
    for it in sec['items']:
        name = it['name']; logo = INT_LOGO.get(name)
        soon = any(c == 'soon' for c, _ in it['tags'])
        ic = f'<i><img src="{R}{logo}" alt="" width="42" height="42"></i>' if logo else f'<i><svg><use href="#i-link"/></svg></i>'
        inner = f'{ic}<div><b>{inline(name)}{badge(it)}</b><span>{strip_md(it.get("text", ""))}</span></div>'
        if it.get('link'):
            out += f'<a class="int" href="{href(it["link"], R)}">{inner}</a>'
        else:
            out += f'<div class="int{" int--soon" if soon else ""}">{inner}</div>'
    return f'<div class="ints" data-stagger>{out}</div>'

def int_acc(sec, R):
    out = ''
    for k, it in enumerate(sec['items']):
        name = it['name']; logo = INT_LOGO.get(name)
        soon = any(c == 'soon' for c, _ in it['tags'])
        ic = f'<i><img src="{R}{logo}" alt="" width="42" height="42"></i>' if logo else '<i><svg><use href="#i-link"/></svg></i>'
        link = f'<a class="link" href="{href(it["link"], R)}">{T("more")} <svg><use href="#i-arrow"/></svg></a>' if it.get('link') else ''
        parts = [x.strip() for x in re.split(r'(?<=\.)\s+', strip_md(it.get('text', ''))) if x.strip()]
        sub = parts[0].rstrip('.') if len(parts) > 1 else ''
        sub_html = f'<small>{sub}</small>' if sub else ''
        out += (f'<div class="iacc{" iacc--soon" if soon else ""}{" is-open" if k == 0 else ""}">'
                f'<button type="button">{ic}<span><b>{inline(name)}{badge(it)}</b>{sub_html}</span><i class="iacc__x"></i></button>'
                f'<div class="iacc__a"><div><p>{inline(it.get("text", ""))}</p>{link}</div></div></div>')
    return f'<div class="iaccs" data-reveal>{out}</div>'

STEP_ICONS = ['i-cal', 'i-upload', 'i-doc', 'i-user', 'i-check', 'i-wallet']
PAGE_RP = ''
def steps(sec, R):
    n = len(sec['items'])
    out = f'<div class="flow flow--{n}{" flow--all" if PAGE_RP == "/yandex/" else ""}"><div class="flow__line"><i></i></div>'
    for k, it in enumerate(sec['items']):
        out += f'<div class="step" data-reveal style="--d:{k*.1:.1f}s"><div class="step__n"><svg><use href="#{STEP_ICONS[k % len(STEP_ICONS)]}"/></svg></div><small>{T("step")} 0{k+1}</small><h3>{inline(it["name"])}</h3><p>{inline(it.get("text", ""))}</p></div>'
    return out + '</div>'

def faq(sec):
    out = ''
    for k, it in enumerate(sec['items']):
        out += f'<div class="q{" is-open" if k == 0 else ""}"><button>{inline(it["name"])}<i></i></button><div class="q__a"><div><p>{inline(it.get("text", ""))}</p></div></div></div>'
    return out

def quotes(sec):
    out = ''
    for it in sec['items']:
        ini = it['who'][:1]
        out += f'<article class="rev" data-reveal><q>{html.escape(it["quote"])}</q><div class="rev__who"><i>{ini}</i><div><b>{html.escape(it["who"])}</b><small>{html.escape(it["co"])}{(", " + it["seg"]) if it["seg"] else ""}</small></div></div></article>'
    return f'<div class="reviews" data-stagger>{out}</div>'

def shift(sec):
    rows = ''.join(f'<div class="shift__row"><div class="shift__was"><span style="color:#ef4444;margin-right:6px">✖</span>{strip_md(it["was"])}</div><div class="shift__arr"><svg><use href="#i-arrow"/></svg></div><div class="shift__now"><span style="color:#22c55e;margin-right:6px">✔</span>{inline(it["now"])}</div></div>' for it in sec['items'])
    return f'<div class="shift" data-reveal><div class="shift__row"><div>{T("was")}</div><div></div><div>{T("now")}</div></div>{rows}</div>'

def checks(items, cls='debt__list'):
    return '<ul class="%s checks">%s</ul>' % (cls, ''.join(f'<li><i><svg><use href="#i-check"/></svg></i><span>{inline(it["check"])}</span></li>' for it in items if 'check' in it))

def text_block(sec, alt=False, R=''):
    paras = ''.join(f'<p>{inline(x, R)}</p>' for x in sec['paras'])
    listed = checks(sec['items']) if sec.get('items') else ''
    return f'''<section class="section{" section--card" if alt else ""}">
  <div class="wrap prose" data-reveal>{eyebrow(sec)}<h2>{inline(sec["title"])}</h2><div class="prose__body">{paras}{listed}</div></div>
</section>'''

def generic_section(sec, R, alt):
    t = sec['type']
    cls = 'section section--card' if alt else 'section'
    if t == 'cards':
        return f'<section class="{cls}"><div class="wrap">{head(sec)}{scrollm(cards(sec, R))}</div></section>'
    if t == 'steps':
        return f'<section class="{cls}"><div class="wrap">{head(sec, PAGE_EB or T("how"), center=True)}{steps(sec, R)}</div></section>'
    if t == 'text':
        return text_block(sec, alt, R)
    if t == 'faq':
        return f'<section class="{cls}" id="faq"><div class="wrap faq"><div data-reveal="left"><p class="eyebrow">{T("faq_eyebrow")}</p><h2>{inline(sec["title"])}</h2><p class="lead" style="margin-top:18px">{T("faq_lead")}</p><a class="btn btn--ghost" href="{href("/faq/", R)}" style="margin-top:28px">{T("faq_all")}</a></div><div class="faq__list" data-reveal="right">{faq(sec)}</div></div></section>'
    if t == 'table':
        return f'<section class="{cls}"><div class="wrap">{head(sec, center=True)}{shift(sec)}</div></section>'
    if t == 'quotes':
        return f'<section class="{cls}" id="reviews"><div class="wrap">{head(sec)}{quotes(sec)}</div></section>'
    if t == 'cta':
        return cta(sec, R)
    return ''

def driver_scene():
    # Вкладки только с панелями. Индексы 0/2/4 закреплены в js/main.js (order = [0, 2, 4]).
    tabs = ''.join(f'<button type="button" data-drv-tab="{i}">{html.escape(x)}</button>' for i, x in enumerate(T('drv_tabs')))
    def tone(v):
        # «−» — поступление, гасит долг; «+» — начисление. Без знака — обычная строка.
        return 'pos' if v.startswith('−') else ('neg' if v.startswith('+') else '')
    events = ''.join(
        f'<li class="ov__ev"><i class="ov__dot {"ov__dot--" + tone(b) if tone(b) else ""}"></i><div><b>{html.escape(a)}</b><em>{html.escape(c)}</em></div><span class="{tone(b)}">{html.escape(b)}</span></li>'
        for a, b, c in T('drv_events'))
    parts = ''.join(f'<li><span>{html.escape(a)}</span><b{" class=zero" if b.startswith("0 ") else ""}>{html.escape(b)}</b></li>' for a, b in T('drv_parts'))
    cols = ''.join(f'<span>{html.escape(x)}</span>' for x in T('drv_pay_cols'))
    pays = ''.join(
        f'<li><b>{html.escape(a)}</b><em>{html.escape(b)}</em><span class="{tone(c)}">{html.escape(c)}</span></li>'
        for a, b, c in T('drv_pays'))
    docs = ''.join(
        f'<li><i><svg><use href="#i-doc"/></svg></i><b>{html.escape(a)}</b><span class="ov__pill{" ov__pill--ok" if k == "ok" else ""}">{html.escape(b)}</span></li>'
        for a, b, k in T('drv_docs'))
    return f'''<div class="phero__vis" data-reveal="scale"><div class="driverplay" data-driverplay data-tab="0" aria-hidden="true">
      <div class="ov">
        <svg class="ovcur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
        <header><b>{T("drv_name")}</b><small>{T("drv_iin")}</small><em>{T("drv_badge")}</em></header>
        <div class="ov__tabs">{tabs}</div>
        <div class="ov__body">
          <div class="ov__pane" data-drv-pane="0">
            <div class="ov__grid">
              <div class="ov__main">
                <section>
                  <header><b>{T("drv_rent")}</b><span class="ov__pill ov__pill--ok">{T("drv_rent_on")}</span></header>
                  <div class="ov__car"><i><svg><use href="#i-car"/></svg></i><div><b>Chevrolet Cobalt</b><span class="plate">015 ADM 02</span></div><em>9 000 ₸<small>{T("drv_per_day")}</small></em></div>
                </section>
                <section>
                  <header><b>{T("drv_events_t")}</b></header>
                  <ul class="ov__evs">{events}</ul>
                </section>
              </div>
              <aside>
                <section data-drv-money>
                  <small>{T("drv_debt")}</small>
                  <b>18 000 ₸</b>
                  <span>{T("drv_deposit")}</span>
                  <i>{T("drv_pay")}</i>
                </section>
                <section>
                  <header><b>{T("drv_parts_t")}</b></header>
                  <ul class="ov__kv">{parts}</ul>
                </section>
              </aside>
            </div>
          </div>
          <div class="ov__pane" data-drv-pane="2">
            <div class="ov__tiles">
              <div class="ov__tile ov__tile--debt"><small>{T("drv_debt")}</small><b>18 000 ₸</b></div>
              <div class="ov__tile"><small>{T("drv_deposit_t")}</small><b>50 000 ₸</b></div>
            </div>
            <section class="ov__journal">
              <header><b>{T("drv_journal_t")}</b></header>
              <div class="ov__cols">{cols}</div>
              <ul>{pays}</ul>
              <footer><span>{T("drv_total")}</span><b>18 000 ₸</b></footer>
            </section>
          </div>
          <div class="ov__pane" data-drv-pane="4">
            <section class="ov__docsec">
              <header><b>{T("drv_docs_t")}</b></header>
              <ul class="ov__docs">{docs}</ul>
            </section>
          </div>
        </div>
      </div>
    </div></div>'''

def drv_scene():
    rows = ''.join(f'<li data-drv-row><i></i><span>{html.escape(x)}</span><b></b></li>' for x in T('drv_checks'))
    return f'''<div class="phero__vis" data-reveal="scale"><div class="drvplay" data-drvplay data-step="0" aria-hidden="true">
      <div class="dcard">
        <header><b>{T("drv_name")}</b><small>{T("drv_iin")}</small></header>
        <ul>{rows}</ul>
        <div class="dcard__ok" data-drv-ok>{T("drv_ok")}</div>
      </div>
    </div></div>'''

def vehicle_scene():
    tabs = ''.join(f'<button type="button" data-veh-tab="{i}">{html.escape(x)}</button>' for i, x in enumerate(T('veh_tabs')))
    docs = ''.join(f'<li><b>{html.escape(a)}</b><em>{html.escape(b)}</em><span class="ov__pill{" ov__pill--ok" if c == "ok" else ""}">{html.escape(d)}</span></li>' for a, b, c, d in T('veh_docs'))
    jobs = ''.join(f'<li><i><svg><use href="#i-wrench"/></svg></i><div><b>{html.escape(a)}</b><em>{html.escape(b)}</em></div><span>{html.escape(c)}</span></li>' for a, b, c in T('veh_jobs'))
    looks = ''.join(f'<li><i><svg><use href="#i-inst"/></svg></i><div><b>{html.escape(a)}</b><em>{html.escape(b)}</em></div><span class="ov__pill{" ov__pill--ok" if c == "ok" else ""}">{html.escape(d)}</span></li>' for a, b, c, d in T('veh_looks'))
    fines = ''.join(f'<li class="ov__fine"><i><svg><use href="#i-alert"/></svg></i><div><b>{html.escape(a)}</b><em><span class="plate plate--sm">015 ADM 02</span> {html.escape(d)}</em></div><span class="neg">{html.escape(c)}</span></li>' for a, b, c, d in T('veh_fines'))
    return f'''<div class="phero__vis" data-reveal="scale"><div class="driverplay" data-vehplay data-tab="0" aria-hidden="true">
      <div class="ov">
        <svg class="ovcur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
        <header><span class="plate">015 ADM 02</span><b>Chevrolet Cobalt</b><em>{T("veh_on")}</em></header>
        <div class="ov__tabs">{tabs}</div>
        <div class="ov__body">
          <div class="ov__pane" data-veh-pane="0">
            <div class="ov__grid">
              <section><header><b>{T("veh_rent")}</b><span class="ov__pill ov__pill--ok">{T("drv_rent_on")}</span></header><div class="ov__car"><i>ЕС</i><div><b>Ерлан С.</b><em>9 000 ₸ / день · {T("veh_since")}</em></div><b class="neg">39 625 ₸</b></div></section>
              <section><header><b>{T("veh_profit")}</b><span>{'окупаемость 86%' if L == 'ru' else 'өтелім 86%'}</span></header><b class="ov__big pos">3 046 000 ₸</b><small>доход 5 136 000 − расход 2 090 000</small></section>
              <section><header><b>{T("veh_to_card")}</b><span class="ov__pill">{T("veh_soon")}</span></header><b class="ov__big">1 200</b><small>{T("veh_km_left")}</small><div class="ov__bar"><i style="width:88%"></i></div></section>
              <section><header><b>{T("veh_docs_t")}</b></header><ul class="ov__docs">{docs}</ul></section>
            </div>
          </div>
          <div class="ov__pane" data-veh-pane="1"><section class="ov__sheet"><header><b>{T("veh_jobs_t")}</b><span class="ov__pill">{T("veh_soon")}</span></header><ul class="ov__rows">{jobs}</ul></section></div>
          <div class="ov__pane" data-veh-pane="2"><section class="ov__sheet"><header><b>{T("veh_looks_t")}</b><span class="ov__pill ov__pill--ok">{'2 осмотра' if L == 'ru' else '2 тексеру'}</span></header><ul class="ov__rows">{looks}</ul></section></div>
          <div class="ov__pane" data-veh-pane="3"><section class="ov__sheet"><header><b>{'Штрафы этой машины' if L == 'ru' else 'Осы көліктің айыппұлдары'}</b><span class="ov__pill">{'26 625 ₸'}</span></header><ul class="ov__rows">{fines}</ul></section></div>
          <div class="ov__pane" data-veh-pane="4">
            <section><header><b>{T("veh_lease")}</b><span class="ov__pill ov__pill--ok">{T("veh_lease_on")}</span></header>
              <div class="ov__tiles"><div><small>{T("veh_pay")}</small><b>128 000 ₸</b></div><div><small>{T("veh_next")}</small><b>28 авг</b></div><div><small>{T("veh_left")}</small><b>4 224 000 ₸</b></div></div>
              <div class="ov__bar"><i style="width:31%"></i></div><small>15 из 48</small>
            </section>
          </div>
        </div>
      </div>
    </div></div>'''

def rent_scene():
    chips = ''.join(f'<button type="button" data-rent-kind="{i}">{html.escape(k)}</button>' for i, k in enumerate(T('rent_kinds')))
    days = 'ПВСЧПСВ' if L == 'ru' else 'ДСССБЖС'
    week = ''.join(f'<i class="{"is-off" if i == 6 else ""}">{days[i]}</i>' for i in range(7))
    facts = []
    for i, row in enumerate(T('rent_facts')):
        a, b = row[0], row[1]
        if i == 0:
            body = f'<div class="rfig rfig--week" aria-hidden="true">{week}</div><small>{html.escape(row[2])}</small>'
        elif i == 1:
            body = f'<div class="rfig rfig--split" aria-hidden="true"><b>{html.escape(row[2])}</b><b>{html.escape(row[3])}</b><i></i><i></i></div>'
        elif i == 2:
            body = f'<div class="rfig rfig--term" aria-hidden="true"><span><b>{html.escape(row[2])}</b><i></i></span><span><b>{html.escape(row[3])}</b><i><em>12</em></i></span></div>'
        else:
            body = f'<div class="rfig rfig--buy" aria-hidden="true"><i></i><span><b>{html.escape(row[2])}</b><b>{html.escape(row[3])}</b></span></div>'
        facts.append(f'<div data-rent-fact="{i}"><b>{html.escape(a)}</b><span>{html.escape(b)}</span>{body}</div>')
    return f'''<div class="phero__vis" data-reveal="scale"><div class="rentplay" data-rentplay data-kind="0" aria-hidden="true">
      <div class="rcard">
        <svg class="rentcur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
        <header><span class="plate">015 ADM 02</span><div><b>Ерлан С.</b><small>Chevrolet Cobalt</small></div></header>
        <div class="rcard__kinds">{chips}</div>
        <div class="rcard__facts">{''.join(facts)}</div>
      </div>
    </div></div>'''

def features_art(R):
    return f'<div class="phero__vis phero__vis--art" data-reveal="scale"><img src="{R}assets/img/features-hero.png" width="846" height="567" alt="" fetchpriority="high"></div>'

def documents_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="docplay" data-docplay data-step="empty" aria-hidden="true">
  <div class="docplay__card">
    <svg class="docplay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
    <header class="docplay__head">
      <div><small>Документ</small><b>Договор аренды</b></div>
      <span class="docplay__status"><i class="docplay__st docplay__st--draft">Черновик</i><i class="docplay__st docplay__st--done">Подписан</i></span>
    </header>
    <p class="docplay__from">Данные подставлены из аренды</p>
    <dl class="docplay__rows">
      <div class="docplay__row" style="--i:0"><dt>Водитель</dt><dd><span class="docplay__ph"></span><span class="docplay__val">Ерлан С.</span></dd></div>
      <div class="docplay__row" style="--i:1"><dt>Машина</dt><dd><span class="docplay__ph"></span><span class="docplay__val"><span class="plate plate--sm">015 ADM 02</span></span></dd></div>
      <div class="docplay__row" style="--i:2"><dt>Модель</dt><dd><span class="docplay__ph"></span><span class="docplay__val">Chevrolet Cobalt 2022</span></dd></div>
      <div class="docplay__row" style="--i:3"><dt>Ставка</dt><dd><span class="docplay__ph"></span><span class="docplay__val">9 000 ₸ в день</span></dd></div>
    </dl>
    <footer class="docplay__foot">
      <div class="docplay__acts">
        <button type="button" class="docplay__btn" data-docplay-btn><span class="docplay__btn-txt">Подписать в eGov</span><span class="docplay__btn-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Подписано</span></button>
        <button type="button" class="docplay__btn docplay__btn--sms">Подписать через SMS</button>
      </div>
      <small class="docplay__hint"><span class="docplay__hint-a">Водитель подписывает в eGov mobile или по SMS</span><span class="docplay__hint-b">Договор в карточке аренды, водителя и машины</span></small>
    </footer>
  </div>
</div></div>'''

def investors_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="invplay" data-invplay data-step="income" aria-hidden="true">
  <div class="invplay__card invplay__card--inv">
    <div class="invplay__head">
      <span class="invplay__eyebrow">Ссылка для инвестора</span>
    </div>
    <div class="invplay__car">
      <span class="plate plate--sm">015 ADM 02</span>
      <span>Chevrolet Cobalt 2022</span>
    </div>
    <div class="invplay__row">
      <span class="invplay__lbl">Доход машины · 30 дней</span>
      <b class="invplay__num" data-inv-income>0 ₸</b>
    </div>
    <div class="invplay__share">
      <div class="invplay__sharehead">
        <span class="invplay__lbl">Доля инвестора 50 %</span>
        <b class="invplay__num invplay__num--acc" data-inv-share>0 ₸</b>
      </div>
      <div class="invplay__bar" data-inv-bar><i></i></div>
      <div class="invplay__split">
        <span>Инвестору <b data-inv-share2>0 ₸</b></span>
        <span>Парку <b data-inv-park>0 ₸</b></span>
      </div>
    </div>
    <div class="invplay__lock" data-inv-lock>
      <svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="7" width="10" height="7" rx="1.6"/><path d="M5.5 7V5a2.5 2.5 0 0 1 5 0v2"/></svg>
      <span>Ставка аренды и водитель инвестору не показываются</span>
    </div>
  </div>

  <div class="invplay__card invplay__card--lease">
    <div class="invplay__head">
      <span class="invplay__eyebrow">Лизинг</span>
      <span class="invplay__period">банк</span>
    </div>
    <div class="invplay__lbl">Остаток</div>
    <b class="invplay__big" data-inv-left>7 200 000 ₸</b>
    <div class="invplay__of">из 7 200 000 ₸</div>
    <svg class="invplay__chart" viewBox="0 0 240 96" preserveAspectRatio="none">
      <defs>
        <linearGradient id="invplay-g" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#F0B100" stop-opacity=".35"/>
          <stop offset="1" stop-color="#F0B100" stop-opacity="0"/>
        </linearGradient>
      </defs>
      <path class="invplay__area" d="M0 94 C40 92 70 86 100 72 C135 56 170 38 200 22 L240 8 L240 96 L0 96 Z" fill="url(#invplay-g)"/>
      <path class="invplay__line" data-inv-line d="M0 94 C40 92 70 86 100 72 C135 56 170 38 200 22 L240 8" fill="none" stroke="#F0B100" stroke-width="2.5" stroke-linecap="round"/>
      <circle class="invplay__dot" cx="240" cy="8" r="4" fill="#0D0D0D"/>
    </svg>
    <div class="invplay__paid">
      <span class="invplay__lbl">Выплачено банку</span>
      <b data-inv-paid>0 ₸</b>
    </div>
  </div>
</div></div>'''


def driver_app():
    """Мокап приложения водителя: готовая картинка (assets/screens/driver-app.webp)."""
    R = './' if L == 'ru' else '../'
    return (f'<div class="drv__app" data-reveal="scale"><img src="{R}assets/screens/driver-app.webp" srcset="{R}assets/screens/driver-app-560.webp 560w, {R}assets/screens/driver-app.webp 1002w" '
            f'sizes="(max-width: 900px) 70vw, 420px" width="1002" height="1496" alt="{T("app_alt")}" loading="lazy" decoding="async"></div>')

def buyout_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="bopage" data-bopage data-step="in" aria-hidden="true">
  <div class="bopage__card">
    <header class="bopage__head">
      <span class="plate">015 ADM 02</span>
      <b>Chevrolet Cobalt · 2022</b>
      <em class="bopage__stage" data-bopage-stage>Взнос</em>
    </header>
    <p class="bopage__who">Водитель <b>Ерлан С.</b> · сменщик Асан</p>

    <div class="bopage__sum">
      <small>Стоимость выкупа</small>
      <b>7 200 000 ₸</b>
      <span class="bopage__lock"><svg viewBox="0 0 24 24"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>зафиксирована в договоре</span>
    </div>

    <div class="bopage__bar">
      <i class="bopage__bar-fill" data-bopage-bar></i>
      <i class="bopage__bar-mark" data-bopage-mark><span>взнос 1 500 000 ₸</span></i>
    </div>

    <div class="bopage__row">
      <div><small>Накоплено</small><b class="bopage__pos" data-bopage-saved>0 ₸</b></div>
      <div><small>Осталось</small><b data-bopage-left>7 200 000 ₸</b></div>
      <div><small>Ставка</small><b>9 000 ₸ <i>в день</i></b></div>
    </div>

    <div class="bopage__pay" data-bopage-pay>
      <i>✓</i>
      <span data-bopage-payline>Ближайший платёж · 9 000 ₸ · во взнос</span>
      <em>−9 000 ₸ к остатку</em>
    </div>

    <div class="bopage__steps">
      <span data-bopage-s0>Взнос</span>
      <span data-bopage-s1>Выкуп</span>
      <span data-bopage-s2>Выкуплено</span>
    </div>
  </div>
</div></div>'''

def shifts_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="shiftplay" data-shiftplay data-step="0">
  <article class="shiftplay__card" aria-label="Одна машина, две аренды по сменам">
    <header class="shiftplay__head">
      <span class="plate">015 ADM 02</span>
      <div>
        <b>Chevrolet Cobalt 2022</b>
        <small>Смены 12/12 · две аренды</small>
      </div>
    </header>

    <div class="shiftplay__day" aria-hidden="true">
      <i class="shiftplay__half shiftplay__half--d"><span>08:00</span>день<span>20:00</span></i>
      <i class="shiftplay__half shiftplay__half--n">ночь<span>08:00</span></i>
      <em class="shiftplay__fine" title="Штраф ПДД, 14:20">14:20</em>
    </div>

    <div class="shiftplay__tabs" role="tablist">
      <button type="button" role="tab" data-shiftplay-tab="0" class="is-on">Ерлан С. · день</button>
      <button type="button" role="tab" data-shiftplay-tab="1">Асан · ночь</button>
    </div>

    <div class="shiftplay__facts">
      <section data-shiftplay-fact="0" class="is-on">
        <div class="shiftplay__row">
          <span>Долг по аренде</span>
          <b class="shiftplay__sum" data-shiftplay-sum="18000">0 ₸</b>
        </div>
        <small>2 смены × 9 000 ₸ не оплачены</small>
        <div class="shiftplay__bar" data-shiftplay-bar="5" aria-hidden="true"><i></i></div>
        <small class="shiftplay__cap">Оплачено 5 смен из 7</small>
        <div class="shiftplay__note shiftplay__note--fine">Штраф ПДД <b>21 625 ₸</b> · 14:20, его смена, был за рулём</div>
      </section>

      <section data-shiftplay-fact="1">
        <div class="shiftplay__row">
          <span>Долг по аренде</span>
          <b class="shiftplay__sum" data-shiftplay-sum="0">0 ₸</b>
        </div>
        <small>7 смен × 9 000 ₸ оплачены</small>
        <div class="shiftplay__bar" data-shiftplay-bar="7" aria-hidden="true"><i></i></div>
        <small class="shiftplay__cap">Оплачено 7 смен из 7</small>
        <div class="shiftplay__note shiftplay__note--ok">Штраф 21 625 ₸ в 14:20 не его: дневная смена. Штрафов ПДД нет</div>
      </section>
    </div>
  </article>
  <svg class="shiftplay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
</div></div>'''

def analytics_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="anaplay" data-anaplay data-step="0" aria-label="Обзор парка за неделю: выручка, машины в аренде, долг">
  <div class="anaplay__head"><b>Обзор парка</b><span>неделя · 14 машин</span></div>
  <section class="anaplay__tile anaplay__tile--rev">
    <small>Выручка</small>
    <b class="anaplay__num" data-anaplay-num="756000" data-anaplay-suffix=" ₸" data-anaplay-at="rev">0 ₸</b>
    <em>84 ставки × 9 000 ₸</em>
    <div class="anaplay__bars" aria-hidden="true">
      <i style="--h:86%"><span>пн</span></i><i style="--h:79%"><span>вт</span></i><i style="--h:93%"><span>ср</span></i><i style="--h:86%"><span>чт</span></i><i style="--h:100%"><span>пт</span></i><i style="--h:71%"><span>сб</span></i><i style="--h:86%"><span>вс</span></i>
    </div>
  </section>
  <div class="anaplay__row">
    <section class="anaplay__tile anaplay__tile--load">
      <small>В аренде</small>
      <b class="anaplay__num"><span data-anaplay-num="12" data-anaplay-at="load">0</span> <u>из 14</u></b>
      <svg class="anaplay__ring" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20"/><circle class="anaplay__arc" cx="24" cy="24" r="20" pathLength="100"/></svg>
      <em>2 машины простаивают</em>
    </section>
    <section class="anaplay__tile anaplay__tile--debt">
      <small>Долг</small>
      <b class="anaplay__num" data-anaplay-num="39625" data-anaplay-suffix=" ₸" data-anaplay-at="debt">0 ₸</b>
      <ul class="anaplay__list">
        <li><span>Ерлан С. <span class="plate plate--sm">015 ADM 02</span></span><b>21 625 ₸</b><i>штраф</i></li>
        <li><span>Асан</span><b>18 000 ₸</b><i>2 ставки</i></li>
      </ul>
    </section>
  </div>
</div></div>'''

def leads_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="leadplay" data-leadplay data-step="in" aria-hidden="true">
  <div class="leadplay__card">
    <svg class="leadplay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>

    <!-- WhatsApp chat (via Wazzup) -->
    <section class="leadplay__chat">
      <header class="leadplay__chathead">
        <i class="leadplay__wa"></i>
        <div><b>Ерлан С.</b><small>WhatsApp · номер парка</small></div>
      </header>
      <div class="leadplay__msgs">
        <div class="leadplay__typing"><i></i><i></i><i></i></div>
        <p class="leadplay__bubble">Здравствуйте! Хочу взять машину в аренду. Cobalt 2022 ещё свободен?<time>12:04</time></p>
      </div>
    </section>

    <!-- lead card appears from the message -->
    <section class="leadplay__lead">
      <div class="leadplay__leadtop">
        <div><small>Заявка из WhatsApp</small><b>Ерлан С.</b></div>
        <span class="leadplay__stage"><span data-leadplay-stage>Новая</span></span>
      </div>

      <div class="leadplay__want">
        <span class="plate plate--sm">015 ADM 02</span>
        <span class="leadplay__wantcar">Chevrolet Cobalt 2022 · 9 000 ₸ в день</span>
      </div>

      <div class="leadplay__track" role="list">
        <i class="leadplay__fill" data-leadplay-fill></i>
        <button type="button" class="leadplay__st is-on" data-leadplay-st="0">Новая</button>
        <button type="button" class="leadplay__st" data-leadplay-st="1">Связались</button>
        <button type="button" class="leadplay__st" data-leadplay-st="2">Документы</button>
        <button type="button" class="leadplay__st" data-leadplay-st="3">Проверка</button>
      </div>

      <ul class="leadplay__checks">
        <li><span>Реестр должников</span><em data-leadplay-c1><i class="leadplay__spin"></i><b>не найден</b></em></li>
        <li><span>Чёрный список парков</span><em data-leadplay-c2><i class="leadplay__spin"></i><b>не найден</b></em></li>
      </ul>
      <small class="leadplay__hint"><span class="leadplay__hint-a">Менеджер ведёт заявку по этапам</span><span class="leadplay__hint-b">Выдачу машины подтверждает менеджер</span></small>
    </section>
  </div>
</div></div>'''

def settings_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="setplay" data-setplay data-step="0">
  <article class="setplay__card" aria-label="Правила парка: график, ставка, способы оплаты">
    <header class="setplay__head">
      <div>
        <b>Правила парка</b>
        <small>Применяются к новым арендам</small>
      </div>
      <span class="setplay__saved" data-setplay-saved>Сохранено</span>
    </header>

    <div class="setplay__row">
      <span class="setplay__lab">График</span>
      <div class="setplay__seg" role="group" aria-label="График">
        <i class="is-on">7/0</i><i>6/1</i>
      </div>
    </div>

    <div class="setplay__row">
      <span class="setplay__lab">Ставка в день</span>
      <b class="setplay__rate" data-setplay-rate="9000">0 ₸</b>
    </div>

    <div class="setplay__row setplay__row--pay">
      <span class="setplay__lab">Способы оплаты</span>
      <ul class="setplay__pays">
        <li><em>Наличные</em><i class="setplay__sw is-on" aria-hidden="true"></i></li>
        <li><em>Перевод</em><i class="setplay__sw is-on" aria-hidden="true"></i></li>
        <li><em>Kaspi · оплата по ссылке</em><button type="button" class="setplay__sw" data-setplay-kaspi role="switch" aria-checked="false" aria-label="Kaspi"></button></li>
      </ul>
    </div>

    <section class="setplay__rent" aria-label="Как правила попадают в аренду">
      <header>
        <span class="plate plate--sm">015 ADM 02</span>
        <div><b>Ерлан С.</b><small>Chevrolet Cobalt 2022</small></div>
      </header>
      <div class="setplay__week" aria-hidden="true">
        <i></i><i></i><i></i><i></i><i></i><i></i><i></i>
      </div>
      <div class="setplay__sum">
        <span>Неделя 7/0 × 9 000 ₸</span>
        <b data-setplay-week="63000">0 ₸</b>
      </div>
      <div class="setplay__chips">
        <span>Наличные</span><span>Перевод</span><span class="setplay__chip--kaspi" data-setplay-chip>Kaspi</span>
      </div>
    </section>
  </article>
  <svg class="setplay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
</div></div>'''

def kaspi_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="kpay" data-kpay data-step="in" aria-hidden="true">
  <div class="kpay__phone">
    <header class="kpay__head">
      <span class="plate">015 ADM 02</span>
      <b>Chevrolet Cobalt · 2022</b>
    </header>
    <p class="kpay__who">Водитель <b>Ерлан С.</b> · ставка 9 000 ₸ в день</p>

    <div class="kpay__debt">
      <small>Долг по аренде</small>
      <b data-kpay-debt>27 000 ₸</b>
      <em data-kpay-debtnote>3 дня не оплачены</em>
    </div>

    <div class="kpay__pick">
      <small>Какие дни закрываете</small>
      <div class="kpay__days">
        <button type="button" class="kpay__day" data-kpay-day="0"><span>4 окт</span><i>9 000 ₸</i></button>
        <button type="button" class="kpay__day" data-kpay-day="1"><span>5 окт</span><i>9 000 ₸</i></button>
        <button type="button" class="kpay__day" data-kpay-day="2"><span>6 окт</span><i>9 000 ₸</i></button>
      </div>
    </div>

    <button type="button" class="kpay__btn" data-kpay-btn>
      <span class="kpay__btn-a" data-kpay-btn-a>Выберите дни</span>
      <span class="kpay__btn-b" data-kpay-btn-b>Оплатить в Kaspi · <b data-kpay-sum>0 ₸</b></span>
    </button>

    <div class="kpay__done" data-kpay-done>
      <i>✓</i>
      <span>Kaspi · <b data-kpay-paid>18 000 ₸</b> · зачислено в аренду</span>
    </div>

    <p class="kpay__foot">
      <span>Ссылка одна на всю аренду</span>
      <span>Комиссия Yume Fleet · <b>0 ₸</b></span>
    </p>

    <div class="kpay__sheet" data-kpay-sheet>
      <div class="kpay__sheet-top"><b>Kaspi.kz</b><span data-kpay-sheet-st>Оплата</span></div>
      <div class="kpay__sheet-sum"><small>К оплате</small><b data-kpay-sheet-sum>18 000 ₸</b></div>
      <div class="kpay__sheet-row"><span>Получатель</span><b>Kaspi парка</b></div>
      <div class="kpay__sheet-row"><span>Комиссия Yume Fleet</span><b>0 ₸</b></div>
      <div class="kpay__sheet-bar"><i data-kpay-sheet-bar></i></div>
    </div>
  </div>

  <svg class="kpay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
</div></div>'''

HUB_ICONS = {
    'user': '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.5 3-6 7-6s7 2.5 7 6" stroke-linecap="round"/>',
    'wallet': '<path d="M4 7h16v10H4z"/><path d="M4 11h16"/>',
    'pin': '<path d="M12 21s-6-5.2-6-10.5a6 6 0 0 1 12 0C18 15.8 12 21 12 21z" stroke-linejoin="round"/><circle cx="12" cy="10.5" r="2.2"/>',
    'doc': '<path d="M6 3h9l4 4v14H6z" stroke-linejoin="round"/><path d="M9 14l2 2 4-5" stroke-linecap="round" stroke-linejoin="round"/>',
    'shield': '<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z" stroke-linejoin="round"/>',
}
def hubcard(small, title, rows):
    """Карточка hubplay (та же вёрстка и тот же js, что у хаба интеграций): строки включаются по одной."""
    li = ''.join(f'''
      <li class="hubplay__row" style="--i:{k}">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">{HUB_ICONS[ic]}</svg></span>
        <span class="hubplay__txt"><b>{t}</b><small>{s}</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>''' for k, (ic, t, s) in enumerate(rows, 1))
    return f'''<div class="phero__vis" data-reveal="scale"><div class="hubplay" data-hubplay data-step="0" aria-hidden="true">
  <div class="hubplay__card">
    <header class="hubplay__head">
      <div><small class="hubplay__rent">{small}</small><b>{title}</b></div>
      <span class="hubplay__count"><b data-hubplay-n>0</b> из {len(rows)}</span>
    </header>
    <div class="hubplay__bar"><i></i></div>
    <ul class="hubplay__list">{li}
    </ul>
    <p class="hubplay__foot">Всё в одной системе</p>
  </div>
</div></div>'''

def tsl(scene, head_small, head_title, rows, total=None):
    """Одна непрерывная сцена: образная часть (svg) перетекает в кусок интерфейса внутри того же кадра. Цикл гоняет js [data-tsl], как у остальных сцен главной."""
    li = ''.join(f'<div class="tsl__r" style="--i:{k}"><span><b>{t}</b><small>{s}</small></span><em class="tsl__v">{v}</em></div>' for k, (t, s, v) in enumerate(rows, 1))
    tot = f'<div class="tsl__sum" style="--i:{len(rows) + 1}"><span>{total[0]}</span><b>{total[1]}</b></div>' if total else ''
    return f'''<div class="phero__vis" data-reveal="scale"><div class="tsl" data-tsl data-stage="0" aria-hidden="true">
  <div class="tsl__frame">
    <div class="tsl__slide tsl__a">{scene}</div>
    <div class="tsl__slide tsl__b">
      <div class="tsl__head"><small>{head_small}</small><b>{head_title} <span class="plate plate--sm">015 ADM 02</span></b></div>
      {li}{tot}
    </div>
  </div>
</div></div>'''

PILL_OK = '<span class="tsl__pill">{}</span>'
PILL_Y = '<span class="tsl__pill tsl__pill--y">{}</span>'

def yandex_story():
    scene = '''<svg viewBox="0 0 480 340" role="img" aria-hidden="true">
  <path class="tsl__dash" d="M156 168H324" stroke="#C9C9C9" stroke-width="2" fill="none"/>
  <g class="tsl-an tsl-fly" style="--dl:.2s"><rect x="164" y="98" width="104" height="26" rx="13" fill="#FFF1C4"/><text x="216" y="116" text-anchor="middle" font-size="13" font-weight="700" fill="#0D0D0D">Ерлан С.</text></g>
  <g class="tsl-an tsl-fly" style="--dl:.7s"><rect x="164" y="128" width="104" height="26" rx="13" fill="#0D0D0D"/><text x="216" y="146" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">015 ADM 02</text></g>
  <g class="tsl-an tsl-fly" style="--dl:1.2s"><rect x="164" y="68" width="104" height="26" rx="13" fill="#FFF1C4"/><text x="216" y="86" text-anchor="middle" font-size="13" font-weight="700" fill="#0D0D0D">Асхат К.</text></g>
  <g class="tsl-an tsl-fly" style="--dl:1.9s"><rect x="164" y="190" width="108" height="32" rx="16" fill="#F0B100"/><text x="218" y="211" text-anchor="middle" font-size="14" font-weight="800" fill="#0D0D0D">9 000 ₸</text></g>
  <g class="tsl-an tsl-fly" style="--dl:2.4s"><rect x="164" y="228" width="108" height="32" rx="16" fill="#F0B100"/><text x="218" y="249" text-anchor="middle" font-size="14" font-weight="800" fill="#0D0D0D">2 000 ₸</text></g>
  <rect x="28" y="108" width="120" height="120" rx="24" fill="#0D0D0D"/>
  <g transform="translate(46 150) scale(2.05)"><path d="M6 0l9 0-3 9-9 0z m18 0l9 0-3 9-9 0z m-12 9l9 0-3 9-9 0z m18 0l9 0-3 9-9 0z" fill="#F0B100"/></g>
  <svg x="332" y="108" width="120" height="120" viewBox="0 0 64 64"><g clip-path="url(#ypclip)"><path d="M0 19.4389C0 14.8518 0 12.5582 0.514154 10.6787C1.86743 5.73202 5.73202 1.86743 10.6787 0.514154C12.5582 0 14.8518 0 19.4389 0H44.5611C49.1482 0 51.4418 0 53.3213 0.514154C58.268 1.86743 62.1326 5.73202 63.4858 10.6787C64 12.5582 64 14.8518 64 19.4389V44.5611C64 49.1482 64 51.4418 63.4858 53.3213C62.1326 58.268 58.268 62.1326 53.3213 63.4858C51.4418 64 49.1482 64 44.5611 64H19.4389C14.8518 64 12.5582 64 10.6787 63.4858C5.73202 62.1326 1.86743 58.268 0.514154 53.3213C0 51.4418 0 49.1482 0 44.5611V19.4389Z" fill="black"/><path fill-rule="evenodd" clip-rule="evenodd" d="M31.9997 56.3197C45.4313 56.3197 56.3197 45.4313 56.3197 31.9997C56.3197 18.5681 45.4313 7.67969 31.9997 7.67969C18.5681 7.67969 7.67969 18.5681 7.67969 31.9997C7.67969 45.4313 18.5681 56.3197 31.9997 56.3197ZM48.2129 19.7633C48.2129 19.7633 42.925 24.6579 42.925 31.9998C42.925 39.3416 48.2129 44.2362 48.2129 44.2362L44.236 48.2131C44.236 48.2131 39.254 42.9252 31.9995 42.9252C24.7451 42.9252 19.7631 48.2131 19.7631 48.2131L15.7862 44.2362C15.7862 44.2362 21.0741 39.3416 21.0741 31.9998C21.0741 24.6579 15.7862 19.7633 15.7862 19.7633L19.7631 15.7864C19.7631 15.7864 24.7888 21.0743 31.9995 21.0743C39.2103 21.0743 44.236 15.7864 44.236 15.7864L48.2129 19.7633Z" fill="#FFC806"/></g><defs><clipPath id="ypclip"><rect width="64" height="64" fill="white"/></clipPath></defs></svg>
  <text x="88" y="254" text-anchor="middle" font-size="13" fill="#727272"><tspan font-weight="800" fill="#0D0D0D">yume</tspan> fleet</text>
  <text x="392" y="254" text-anchor="middle" font-size="13" fill="#727272">Яндекс Про</text>
  <g class="tsl-an tsl-in" style="--dl:3.2s"><circle cx="148" cy="108" r="14" fill="#1F9D5B"/><path d="M141 108l5 5 9-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text class="tsl-an tsl-io" style="--dl:.1s;--du:2.7s" x="240" y="305" text-anchor="middle" font-size="16" font-weight="700" fill="#0D0D0D">Водители и машины подтягиваются сами</text>
  <text class="tsl-an tsl-in" style="--dl:2.8s" x="240" y="305" text-anchor="middle" font-size="16" font-weight="700" fill="#0D0D0D">Аренда и депозит с баланса Яндекса</text>
</svg>'''
    return tsl(scene, 'Яндекс Про · автосписание', 'Ерлан С.', [
        ('Баланс в Яндексе', 'Пополняет водитель', '14 200 ₸'),
        ('Аренда за день', 'Автосписание', '9 000 ₸ ' + PILL_OK.format('Списано')),
        ('Долг по аренде', 'Закрыт с баланса', '0 ₸'),
        ('Депозит', 'Пополнение с баланса Яндекса', '+ 2 000 ₸')])

def share_story():
    scene = '''<svg viewBox="0 0 480 340" role="img" aria-hidden="true">
  <text x="240" y="38" text-anchor="middle" font-size="15" font-weight="700" fill="#727272">Касса смены 18 000 ₸</text>
  <path d="M240 50v26" stroke="#C9C9C9" stroke-width="2" stroke-linecap="round" fill="none"/><path d="M232 70l8 9 8-9" stroke="#C9C9C9" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  <circle cx="240" cy="170" r="78" fill="none" stroke="#0D0D0D" stroke-width="38"/>
  <circle class="tsl-an tsl-share" style="opacity:1" cx="240" cy="170" r="78" fill="none" stroke="#F0B100" stroke-width="38" stroke-dasharray="0 490.1" transform="rotate(-90 240 170)"/>
  <text class="tsl-an tsl-seg" style="--dl:.15s" x="240" y="182" text-anchor="middle" font-size="34" font-weight="900" fill="#0D0D0D">50/50</text>
  <text class="tsl-an tsl-seg" style="--dl:1.95s" x="240" y="182" text-anchor="middle" font-size="34" font-weight="900" fill="#0D0D0D">60/40</text>
  <text class="tsl-an tsl-seg tsl-seg--last" style="--dl:3.75s" x="240" y="182" text-anchor="middle" font-size="34" font-weight="900" fill="#0D0D0D">70/30</text>
  <circle cx="92" cy="292" r="8" fill="#F0B100"/><text x="108" y="297" font-size="15" font-weight="700" fill="#0D0D0D">Доля парка</text>
  <circle cx="276" cy="292" r="8" fill="#0D0D0D"/><text x="292" y="297" font-size="15" font-weight="700" fill="#0D0D0D">Остаётся водителю</text>
  <text x="240" y="328" text-anchor="middle" font-size="13" fill="#727272">Процент задаёте вы</text>
</svg>'''
    return tsl(scene, 'Смена · Яндекс Про', 'Ерлан С.', [
        ('Касса смены', 'Заказы за вычетом комиссий Яндекса', '18 000 ₸'),
        ('Доля парка', '50% от кассы', '9 000 ₸'),
        ('Водителю', 'Остаётся после доли', '9 000 ₸')], ('Списано с баланса Яндекса', '9 000 ₸'))

def tolls_story():
    scene = '''<svg viewBox="0 0 480 340" role="img" aria-hidden="true">
  <text class="tsl-an tsl-io" style="--dl:.1s;--du:2.6s" x="240" y="40" text-anchor="middle" font-size="16" font-weight="700" fill="#0D0D0D">Машина проезжает платный участок</text>
  <text class="tsl-an tsl-in" style="--dl:2.7s" x="240" y="40" text-anchor="middle" font-size="16" font-weight="700" fill="#0D0D0D">Долг ложится на водителя за рулём</text>
  <rect x="0" y="190" width="480" height="84" fill="#2A2A2A"/>
  <path class="tsl__dash" d="M0 232H480" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>
  <g class="tsl-an tsl-drive" style="opacity:1"><path d="M8 238 Q8 229 17 227 L30 225 L44 209 Q47 205 54 205 L86 205 Q92 205 97 209 L108 223 L118 227 Q126 229 126 238 L126 243 Q126 248 120 248 L113 248 A13 13 0 0 1 87 248 L47 248 A13 13 0 0 1 21 248 L14 248 Q8 248 8 243Z" fill="#F0B100"/><rect x="61" y="195" width="18" height="9" rx="2.5" fill="#0D0D0D"/><path d="M50 223 L58 211 L84 211 L94 223Z" fill="#0D0D0D"/><rect x="69" y="211" width="4" height="12" fill="#F0B100"/><rect x="8" y="240" width="118" height="3.5" fill="#0D0D0D" opacity=".35"/><circle cx="34" cy="248" r="10" fill="#0D0D0D" stroke="#fff" stroke-width="2"/><circle cx="34" cy="248" r="3.5" fill="#fff"/><circle cx="100" cy="248" r="10" fill="#0D0D0D" stroke="#fff" stroke-width="2"/><circle cx="100" cy="248" r="3.5" fill="#fff"/><circle cx="121" cy="235" r="3" fill="#fff"/></g>
  <path d="M146 190V110M234 190V110" stroke="#0D0D0D" stroke-width="6" stroke-linecap="round"/><rect x="132" y="84" width="116" height="30" rx="8" fill="#0D0D0D"/><text x="190" y="105" text-anchor="middle" font-size="14" font-weight="800" fill="#fff">БАКАД</text>
  <path d="M306 190V110M394 190V110" stroke="#0D0D0D" stroke-width="6" stroke-linecap="round"/><rect x="282" y="84" width="136" height="30" rx="8" fill="#F0B100"/><text x="350" y="105" text-anchor="middle" font-size="14" font-weight="800" fill="#0D0D0D">КазАвтоЖол</text>
  <g class="tsl-an tsl-drop" style="--dl:1.45s;--dx:40px;--dy:112px"><rect x="150" y="124" width="82" height="26" rx="13" fill="#D6453D"/><text x="191" y="142" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">−440 ₸</text></g>
  <g class="tsl-an tsl-drop" style="--dl:2.35s;--dx:-50px;--dy:112px"><rect x="310" y="124" width="82" height="26" rx="13" fill="#D6453D"/><text x="351" y="142" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">−650 ₸</text></g>
  <rect x="130" y="284" width="220" height="44" rx="14" fill="#F3F3F3"/><circle cx="156" cy="306" r="13" fill="#0D0D0D"/><text x="156" y="311" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">Е</text>
  <text x="178" y="311" font-size="15" font-weight="700" fill="#0D0D0D">Ерлан С.</text>
  <text class="tsl-an tsl-io" style="--dl:1.9s;--du:1.2s" x="336" y="311" text-anchor="end" font-size="15" font-weight="800" fill="#D6453D">440 ₸</text>
  <text class="tsl-an tsl-in" style="--dl:3.1s" x="336" y="311" text-anchor="end" font-size="15" font-weight="800" fill="#D6453D">1 090 ₸</text>
</svg>'''
    return tsl(scene, 'Платные дороги', 'Ерлан С.', [
        ('БАКАД', 'Проезд 08:42', '440 ₸ ' + PILL_Y.format('На водителе')),
        ('КазАвтоЖол', 'Проезд 17:15', '650 ₸ ' + PILL_Y.format('На водителе'))], ('Долг по дорогам', '1 090 ₸'))

def hub_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="hubplay" data-hubplay data-step="0" aria-hidden="true">
  <div class="hubplay__card">
    <header class="hubplay__head">
      <div><small class="hubplay__rent">Аренда <span class="plate plate--sm">015 ADM 02</span></small><b>Сервисы Казахстана</b></div>
      <span class="hubplay__count"><b data-hubplay-n>0</b> из 7</span>
    </header>
    <div class="hubplay__bar"><i></i></div>
    <ul class="hubplay__list">
      <li class="hubplay__row" style="--i:0">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M5 20c0-3.5 3-6 7-6s7 2.5 7 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span>
        <span class="hubplay__txt"><b>Яндекс Про</b><small>Автосписание аренды с баланса</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
      <li class="hubplay__row" style="--i:1">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><path d="M4 7h16v10H4z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 11h16" stroke="currentColor" stroke-width="1.8"/></svg></span>
        <span class="hubplay__txt"><b>Kaspi Pay</b><small>9 000 ₸ по ссылке, зачислено в аренду</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
      <li class="hubplay__row" style="--i:2">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><path d="M6 3h9l4 4v14H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 14l2 2 4-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        <span class="hubplay__txt"><b>eGov mobile</b><small>Договор подписан, Ерлан С.</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
      <li class="hubplay__row" style="--i:3">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 8v5M12 16h.01" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span>
        <span class="hubplay__txt"><b>Штрафы ПДД</b><small>Постановление 21 625 ₸ с протоколом</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
      <li class="hubplay__row" style="--i:4">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M5 20c0-3.5 3-6 7-6s7 2.5 7 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span>
        <span class="hubplay__txt"><b>Реестр должников</b><small>Ерлан С. проверен до выдачи</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
      <li class="hubplay__row" style="--i:5">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><path d="M12 21s-6-5.2-6-10.5a6 6 0 0 1 12 0C18 15.8 12 21 12 21z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="10.5" r="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></span>
        <span class="hubplay__txt"><b>GPS</b><small>Wialon, ГЛОНАССSoft, Globars и другие</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
      <li class="hubplay__row" style="--i:6">
        <span class="hubplay__ico"><svg viewBox="0 0 24 24"><path d="M12 21s-6-5.2-6-10.5a6 6 0 0 1 12 0C18 15.8 12 21 12 21z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="10.5" r="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></span>
        <span class="hubplay__txt"><b>Платные дороги</b><small>БАКАД, КазАвтоЖол</small></span>
        <span class="hubplay__ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </li>
    </ul>
    <p class="hubplay__foot">Всё в одной системе</p>
  </div>
</div></div>'''

def egov_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="egovplay" data-egovplay data-step="in" aria-hidden="true">
  <div class="egovplay__phone">
    <header class="egovplay__head">
      <small>Документ</small>
      <div class="egovplay__title">
        <b>Договор аренды</b>
        <em class="egovplay__st" data-egovplay-st>Ожидает подписи</em>
      </div>
    </header>

    <dl class="egovplay__rows">
      <div><dt>Водитель</dt><dd>Ерлан С.</dd></div>
      <div><dt>Машина</dt><dd><span class="plate plate--sm">015 ADM 02</span></dd></div>
      <div><dt>Модель</dt><dd>Chevrolet Cobalt 2022</dd></div>
      <div><dt>Ставка</dt><dd>9 000 ₸ в день</dd></div>
    </dl>
    <p class="egovplay__from">Данные подставлены из аренды</p>

    <button type="button" class="egovplay__btn" data-egovplay-btn>
      <span class="egovplay__btn-a" data-egovplay-btn-a>Подписать в eGov mobile</span>
      <span class="egovplay__btn-b"><i>✓</i> Подписано в eGov mobile</span>
    </button>
    <p class="egovplay__hint" data-egovplay-hint>Подписывает водитель, приезжать в офис не нужно</p>

    <div class="egovplay__pdf" data-egovplay-pdf>
      <i class="egovplay__pdf-ic">PDF</i>
      <div>
        <b>Договор аренды · 015 ADM 02.pdf</b>
        <small>В карточке аренды, водителя и машины</small>
      </div>
    </div>

    <div class="egovplay__sheet" data-egovplay-sheet>
      <div class="egovplay__sheet-top"><b>eGov mobile</b><span data-egovplay-sheet-st>Подписание</span></div>
      <div class="egovplay__sheet-doc"><small>Документ</small><b>Договор аренды</b></div>
      <div class="egovplay__sheet-row"><span>Подписывает</span><b>Ерлан С.</b></div>
      <div class="egovplay__sheet-row"><span>Способ</span><b>ЭЦП</b></div>
      <div class="egovplay__sheet-bar"><i data-egovplay-bar></i></div>
    </div>
  </div>

  <svg class="egovplay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
</div></div>'''

def erap_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="erapplay" data-erapplay data-step="in" aria-hidden="true">
  <div class="erapplay__card">
    <header class="erapplay__head">
      <span class="erapplay__src"><i></i>Постановление · пришло</span>
      <em class="erapplay__stage" data-erapplay-stage>Протокол</em>
    </header>

    <div class="erapplay__proto">
      <div>
        <b>Превышение скорости</b>
        <small>4 окт · 14:32 · Алматы, пр. Абая</small>
      </div>
      <b class="erapplay__sum">21 625 ₸</b>
    </div>

    <div class="erapplay__row erapplay__car" data-erapplay-car>
      <small>Госномер</small>
      <div class="erapplay__carline">
        <span class="plate">015 ADM 02</span>
        <span class="erapplay__arrow">→</span>
        <b class="erapplay__model">Chevrolet Cobalt · 2022</b>
      </div>
    </div>

    <div class="erapplay__row erapplay__who" data-erapplay-who>
      <small>Кто был за рулём в 14:32</small>
      <div class="erapplay__shift">
        <span class="erapplay__seg erapplay__seg--a" data-erapplay-seg-a>Ерлан С. · 08–20</span>
        <span class="erapplay__seg erapplay__seg--b">Асан · 20–08</span>
        <i class="erapplay__mark" data-erapplay-mark><span>14:32</span></i>
      </div>
      <p class="erapplay__found" data-erapplay-found><i>✓</i><b>Ерлан С.</b> был за рулём · смена 08:00–20:00</p>
    </div>

    <div class="erapplay__debt" data-erapplay-debt>
      <small>К долгу водителя</small>
      <b data-erapplay-amount>+0 ₸</b>
      <em>оплата сверяется</em>
    </div>

    <div class="erapplay__steps">
      <span data-erapplay-s0>Протокол</span>
      <span data-erapplay-s1>Госномер</span>
      <span data-erapplay-s2>Водитель</span>
      <span data-erapplay-s3>В долг</span>
    </div>
  </div>
</div></div>'''

def debtors_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="debtplay" data-debtplay data-step="in" aria-hidden="true">
  <div class="debtplay__card">
    <header class="debtplay__head">
      <div class="debtplay__who">
        <small>Заявка из WhatsApp</small>
        <b>Ерлан С.</b>
        <span>ИИН 90••••••••12</span>
      </div>
      <div class="debtplay__car">
        <span class="plate plate--sm">015 ADM 02</span>
        <em>Chevrolet Cobalt · 2022</em>
      </div>
    </header>

    <div class="debtplay__row">
      <div class="debtplay__src">
        <i class="debtplay__ico"></i>
        <div>
          <b>Реестр должников</b>
          <span>data.egov.kz · запрос по ИИН</span>
        </div>
      </div>
      <div class="debtplay__res">
        <span class="debtplay__wait" data-debtplay-wait>Проверяем…</span>
        <span class="debtplay__ok">✓ Чисто</span>
      </div>
    </div>
    <div class="debtplay__bar"><i data-debtplay-bar></i></div>

    <p class="debtplay__verdict">
      <span class="debtplay__verdict-a">Запрос по ИИН отправлен</span>
      <span class="debtplay__verdict-b">Исполнительных производств нет · проверено <b data-debtplay-date>6 окт, 10:42</b></span>
    </p>

    <div class="debtplay__issue">
      <div class="debtplay__issue-txt">
        <small>Выдача машины</small>
        <b class="debtplay__issue-a">Ждёт проверки</b>
        <b class="debtplay__issue-b">Можно выдавать</b>
      </div>
      <span class="debtplay__lock" aria-hidden="true"><i></i></span>
    </div>

    <p class="debtplay__foot">Результат и дата остаются в карточке водителя. Повторим перед договором.</p>
  </div>
</div></div>'''

def blacklist_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="blplay" data-blplay data-step="in" aria-hidden="true">
  <div class="blplay__card">
    <header class="blplay__head">
      <span class="blplay__src"><svg viewBox="0 0 24 24"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 11h6M9 14h4"/></svg>Заявка из WhatsApp</span>
      <em class="blplay__status" data-blplay-status>Проверяем</em>
    </header>

    <p class="blplay__who"><b>Ерлан С.</b> · просит <b>Chevrolet Cobalt 2022</b></p>
    <p class="blplay__ask"><span class="plate plate--sm">015 ADM 02</span><span>ставка 9 000 ₸ в день · сменщик Асан</span></p>

    <ul class="blplay__checks">
      <li class="blplay__check" data-blplay-row="debt">
        <i class="blplay__bar"><b data-blplay-bar="debt"></b></i>
        <span class="blplay__name">Реестр должников</span>
        <em class="blplay__res" data-blplay-res="debt">ищем…</em>
      </li>
      <li class="blplay__check" data-blplay-row="list">
        <i class="blplay__bar"><b data-blplay-bar="list"></b></i>
        <span class="blplay__name">Чёрный список парков</span>
        <em class="blplay__res" data-blplay-res="list">ищем…</em>
      </li>
    </ul>

    <div class="blplay__hit" data-blplay-hit><div class="blplay__hit-in"><div class="blplay__hit-box">
      <div class="blplay__hit-top">
        <span class="blplay__flag"><svg viewBox="0 0 24 24"><path d="M12 3l9.5 17h-19z"/><path d="M12 10v4M12 17.5v.5"/></svg>Запись другого парка</span>
        <small>не ваша · на Yume Fleet</small>
      </div>
      <p class="blplay__reason"><small>Причина</small><b>Совершил ДТП</b></p>
      <p class="blplay__foot" data-blplay-foot>Оба результата — в карточке водителя до выдачи</p>
    </div></div></div>
  </div>
</div></div>'''

def wazzup_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="wazplay" data-wazplay data-step="in" aria-hidden="true">
  <div class="wazplay__card">

    <!-- left: WhatsApp chat inside the system -->
    <section class="wazplay__chat">
      <header class="wazplay__head">
        <i class="wazplay__wa"></i>
        <div class="wazplay__who"><b>Ерлан С.</b><small>номер парка</small></div>
        <span class="wazplay__tag">в системе</span>
      </header>

      <div class="wazplay__msgs">
        <p class="wazplay__day">Сегодня</p>

        <div class="wazplay__typing" data-wazplay-typing><i></i><i></i><i></i></div>

        <p class="wazplay__bubble wazplay__bubble--in" data-wazplay-in>
          Здравствуйте! Сколько у меня сейчас долг по аренде?
          <time>12:04</time>
        </p>

        <p class="wazplay__bubble wazplay__bubble--out" data-wazplay-out>
          Ерлан, долг <b>27 000 ₸</b>: 4, 5 и 6 октября по 9 000 ₸.
          <time>12:05</time>
        </p>
        <small class="wazplay__from" data-wazplay-from>Менеджер · с номера парка</small>
      </div>
    </section>

    <!-- right: who writes, his rental and debt -->
    <aside class="wazplay__side">
      <small class="wazplay__sidecap">Рядом с чатом</small>

      <div class="wazplay__drv">
        <b>Ерлан С.</b>
        <span>водитель · сменщик Асан</span>
      </div>

      <div class="wazplay__car">
        <span class="plate plate--sm">015 ADM 02</span>
        <span class="wazplay__carname">Chevrolet Cobalt 2022</span>
      </div>

      <dl class="wazplay__rows">
        <div><dt>Аренда</dt><dd>9 000 ₸ в день</dd></div>
        <div class="wazplay__debt" data-wazplay-debtrow>
          <dt>Долг</dt>
          <dd><b data-wazplay-debt>0 ₸</b><em>3 дня не оплачены</em></dd>
        </div>
      </dl>

      <small class="wazplay__foot">Переписка остаётся в Yume Fleet</small>
    </aside>

  </div>
</div></div>'''

def wialon_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="gpsplay" data-gpsplay data-step="0" aria-label="Карточка машины 015 ADM 02: местоположение по GPS-трекеру и пробег">
  <div class="gpsplay__head">
    <div class="gpsplay__car">
      <span class="plate">015 ADM 02</span>
      <div><b>Chevrolet Cobalt</b><span>2022 · в аренде</span></div>
    </div>
    <span class="gpsplay__src"><i></i>GPS-трекер</span>
  </div>

  <section class="gpsplay__tile gpsplay__tile--map">
    <div class="gpsplay__lab"><small>Местоположение</small><em class="gpsplay__city">Алматы</em></div>
    <svg class="gpsplay__map" viewBox="0 0 460 150" preserveAspectRatio="none" aria-hidden="true">
      <g class="gpsplay__streets">
        <path d="M0 38 H460"/><path d="M0 96 H460"/><path d="M0 128 H460"/>
        <path d="M70 0 V150"/><path d="M165 0 V150"/><path d="M262 0 V150"/><path d="M372 0 V150"/>
        <path d="M0 68 H262"/><path d="M262 68 L460 20"/>
      </g>
      <path class="gpsplay__trail" pathLength="100" d="M18 128 H70 V96 H165 V38 H262 V68 L330 68"/>
      <g class="gpsplay__pin" transform="translate(330 68)">
        <circle class="gpsplay__pulse" r="8"/>
        <circle r="7" fill="#fff" stroke="#0D0D0D" stroke-width="2"/>
        <circle r="3" fill="#F0B100"/>
      </g>
    </svg>
  </section>

  <div class="gpsplay__row">
    <section class="gpsplay__tile gpsplay__tile--odo">
      <small>Пробег</small>
      <b class="gpsplay__num" data-gpsplay-num="48312" data-gpsplay-suffix=" км" data-gpsplay-at="odo">0 км</b>
      <em>по трекеру, без звонка водителю</em>
    </section>
    <section class="gpsplay__tile gpsplay__tile--rent">
      <small>Аренда</small>
      <b class="gpsplay__who">Ерлан С.</b>
      <em>ставка 9 000 ₸ в сутки · сменщик Асан</em>
    </section>
  </div>

  <p class="gpsplay__foot">Подключается по запросу: напишите, какие трекеры стоят в парке.</p>
</div></div>'''

def ai_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="aiplay" data-aiplay data-step="in" aria-hidden="true">
  <div class="aiplay__card">
    <header class="aiplay__head">
      <span class="aiplay__src"><i></i>Главная парка · ИИ-ассистент</span>
      <em class="aiplay__stage" data-aiplay-stage>Вопрос</em>
    </header>

    <div class="aiplay__ask">
      <div class="aiplay__input" data-aiplay-input>
        <span class="aiplay__ph" data-aiplay-ph>Спросите о парке словами…</span>
        <span class="aiplay__text" data-aiplay-text></span><i class="aiplay__caret" data-aiplay-caret></i>
      </div>
      <button class="aiplay__btn" type="button" tabindex="-1" data-aiplay-btn><b data-aiplay-btn-b>Спросить</b></button>
    </div>

    <div class="aiplay__answer" data-aiplay-answer>
      <div class="aiplay__skel" aria-hidden="true">
        <i></i><i></i><i></i>
        <div class="aiplay__think"><b></b><b></b><b></b><span>Смотрю аренды и долги</span></div>
      </div>
      <p class="aiplay__lead">Долг есть у <b>одного</b> водителя</p>
      <div class="aiplay__row">
        <div class="aiplay__who">
          <b>Ерлан С.</b>
          <small><span class="plate">015 ADM 02</span><span>Chevrolet Cobalt 2022</span></small>
        </div>
        <div class="aiplay__num">
          <b data-aiplay-days>0 дней</b>
          <small>просрочка</small>
        </div>
        <div class="aiplay__num aiplay__num--sum">
          <b data-aiplay-sum>0 ₸</b>
          <small>2 × 9 000 ₸ в день</small>
        </div>
      </div>
      <p class="aiplay__foot">Второй сменщик Асан — без долга</p>
    </div>

    <div class="aiplay__steps">
      <span data-aiplay-s0>Вопрос</span>
      <span data-aiplay-s1>Данные парка</span>
      <span data-aiplay-s2>Ответ</span>
    </div>
  </div>
  <svg class="aiplay__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
</div></div>'''

def perehod_scene():
    return '''<div class="phero__vis" data-reveal="scale"><div class="moveplay" data-moveplay data-step="in" aria-hidden="true">
  <div class="moveplay__card">
    <header class="moveplay__head">
      <span class="moveplay__from">Yume Cloud</span>
      <svg class="moveplay__arrow" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
      <span class="moveplay__to">Yume Fleet</span>
      <em class="moveplay__count"><b data-moveplay-count>0</b> из 3</em>
    </header>

    <div class="moveplay__bar"><i data-moveplay-bar></i></div>

    <ul class="moveplay__list">
      <li class="moveplay__row" data-moveplay-row="cars">
        <i class="moveplay__check"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg></i>
        <div class="moveplay__body">
          <b>Машины</b>
          <span><span class="plate plate--sm">015 ADM 02</span> Chevrolet Cobalt · 2022</span>
        </div>
        <small class="moveplay__state" data-moveplay-state>в очереди</small>
      </li>
      <li class="moveplay__row" data-moveplay-row="drivers">
        <i class="moveplay__check"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg></i>
        <div class="moveplay__body">
          <b>Водители</b>
          <span>Ерлан С. · сменщик Асан</span>
        </div>
        <small class="moveplay__state" data-moveplay-state>в очереди</small>
      </li>
      <li class="moveplay__row" data-moveplay-row="rents">
        <i class="moveplay__check"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg></i>
        <div class="moveplay__body">
          <b>Аренды</b>
          <span><i>9 000 ₸ в день</i><i>выкуп 7 200 000 ₸</i><i>взнос 1 500 000 ₸</i></span>
        </div>
        <small class="moveplay__state" data-moveplay-state>в очереди</small>
      </li>
    </ul>

    <footer class="moveplay__foot" data-moveplay-foot>
      <span class="moveplay__tag"><svg viewBox="0 0 24 24"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>Цена прежняя</span>
      <span class="moveplay__tag"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg>Данные переносим мы</span>
    </footer>
  </div>
</div></div>'''

def fines_scene(R=''):
    """Камера снимает машину, потом штраф появляется в системе."""
    C = {'ru': dict(cam='Камера', vio='Превышение скорости', title='Штраф ПДД', new='Новый', debt='В долг', paper='ПОСТАНОВЛЕНИЕ',
                    date='12 окт · 14:20', disc='скидка −50% до 18 окт', wait='ищем…', who='Ерлан С. · был за рулём'),
         'kk': dict(cam='Камера', vio='Жылдамдықты асыру', title='ЖҚЕ айыппұлы', new='Жаңа', debt='Қарызға', paper='ҚАУЛЫ',
                    date='12 қаз · 14:20', disc='18 қазанға дейін −50% жеңілдік', wait='іздейміз…', who='Ерлан С. · рөлде болған')}[L]
    return f'''<div class="phero__vis" data-reveal="scale"><div class="camplay" data-camplay data-step="shot" aria-hidden="true">
  <div class="camplay__stage">
    <div class="camplay__shot">
      <div class="camplay__kicker">{C["cam"]}</div>
      <div class="camplay__view">
        <img class="camplay__carpic" src="{R}assets/img/cam-car.png" width="1086" height="593" alt="Chevrolet Cobalt · 2022">
      </div>
      <div class="camplay__reason">{C["vio"]}</div>
    </div>
    <div class="camplay__card">
      <div class="camplay__head">
        <div class="camplay__title">{C["title"]}</div>
        <div class="camplay__badges">
          <span class="camplay__badge camplay__badge--new">{C["new"]}</span>
          <span class="camplay__badge camplay__badge--debt">{C["debt"]}</span>
        </div>
      </div>
      <div class="camplay__body">
        <div class="camplay__paper" aria-hidden="true">
          <small>{C["paper"]}</small>
          <b>0000123980</b>
          <i></i><i></i><i class="is-short"></i>
          <span>{C["date"]}</span>
          <em>21 625 ₸</em>
        </div>
        <div class="camplay__info">
          <span class="plate">015 ADM 02</span>
          <div class="camplay__vio">{C["vio"]}</div>
          <div class="camplay__sum">21 625 ₸</div>
          <div class="camplay__disc">{C["disc"]}</div>
        </div>
      </div>
      <div class="camplay__who">
        <div class="camplay__who-wait">{C["wait"]}</div>
        <div class="camplay__who-name">{C["who"]}</div>
      </div>
    </div>
  </div>
</div></div>'''

def finance_scene():
    """Та же лента, что на главной: одна анимация, а не вторая таблица."""
    return f'''<div class="phero__vis" data-reveal="scale"><div class="ledger">
      <div class="ledger__head"><b>{T("ledger_head")}</b><span><i></i> <em class="ledger__event">{T("ledger_live")}</em></span></div>
      <table><thead><tr>{''.join(f'<th>{c}</th>' for c in T("ledger_cols"))}</tr></thead><tbody></tbody></table>
      <div class="ledger__foot"><span>{T("ledger_foot")}</span><b>33 500 ₸</b></div>
    </div></div>'''

# ------------------------------------------------- сцены для статей блога
def pdocs_scene(R=''):
    """Блок «Документы» в карточке аренды: три документа подписываются один за другим."""
    C = {'ru': dict(rent='Аренда №1042', who='Ерлан С.', cnt='из 3 подписано', wait='Ждёт подписи',
                    docs=[('Договор аренды', '9 000 ₸ в день · посуточно', 'eGov · 12:05'),
                          ('Акт приёма-передачи', 'Chevrolet Cobalt · пробег 84 320 км', 'eGov · 12:06'),
                          ('Путевой лист', 'на смену 12 мая', 'SMS · 12:07')],
                    foot='Все документы подписаны — машину можно выдавать'),
         'kk': dict(rent='Жалдау №1042', who='Ерлан С.', cnt='3-тен қол қойылды', wait='Қол күтуде',
                    docs=[('Жалдау шарты', 'күніне 9 000 ₸ · тәуліктік', 'eGov · 12:05'),
                          ('Қабылдау-тапсыру актісі', 'Chevrolet Cobalt · жүрісі 84 320 км', 'eGov · 12:06'),
                          ('Жол парағы', '12 мамырдағы ауысымға', 'SMS · 12:07')],
                    foot='Барлық құжатқа қол қойылды — көлікті беруге болады')}[L]
    rows = ''.join(f'''<li class="pdocs__row" data-pdocs-row style="--i:{i}">
      <i class="pdocs__ico"><svg><use href="#i-doc"/></svg></i>
      <div class="pdocs__name"><b>{html.escape(a)}</b><em>{html.escape(b)}</em></div>
      <span class="pdocs__st"><em class="pdocs__wait">{C["wait"]}</em><em class="pdocs__ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>{html.escape(c)}</em></span>
    </li>''' for i, (a, b, c) in enumerate(C['docs']))
    return f'''<div class="pdocs" data-pdocs aria-hidden="true">
  <header class="pdocs__head">
    <div><small>{C["rent"]}</small><b>{C["who"]} · <span class="plate plate--sm">015 ADM 02</span></b></div>
    <span class="pdocs__cnt"><i data-pdocs-cnt>0</i> {C["cnt"]}</span>
  </header>
  <ul class="pdocs__list">{rows}</ul>
  <footer class="pdocs__foot">{C["foot"]}</footer>
</div>'''

def prent_scene(R=''):
    """Карточка аренды целиком: долг, документы, осмотры и штрафы рядом."""
    C = {'ru': dict(rent='Аренда №1042', who='Ерлан С. · Chevrolet Cobalt', on='активна',
                    tiles=[('Долг', '39 625 ₸', '4 дня просрочки', 'neg'),
                           ('Документы', '3 из 3', 'подписаны', 'pos'),
                           ('Осмотры', '2', 'выдача и возврат', ''),
                           ('Штрафы ПДД', '21 625 ₸', '1 постановление', '')],
                    foot='Посуточно · 9 000 ₸ в день · с 1 сентября'),
         'kk': dict(rent='Жалдау №1042', who='Ерлан С. · Chevrolet Cobalt', on='белсенді',
                    tiles=[('Қарыз', '39 625 ₸', '4 күн мерзімі өткен', 'neg'),
                           ('Құжаттар', '3-тен 3', 'қол қойылған', 'pos'),
                           ('Тексерулер', '2', 'беру және қайтару', ''),
                           ('ЖҚЕ айыппұлдары', '21 625 ₸', '1 қаулы', '')],
                    foot='Тәуліктік · күніне 9 000 ₸ · 1 қыркүйектен')}[L]
    tiles = ''.join(f'''<article class="prent__tile" data-prent-tile style="--i:{i}">
      <small>{html.escape(a)}</small><b class="{k}">{html.escape(b)}</b><em>{html.escape(c)}</em></article>''' for i, (a, b, c, k) in enumerate(C['tiles']))
    return f'''<div class="prent" data-prent aria-hidden="true">
  <header class="prent__head">
    <span class="plate">015 ADM 02</span>
    <div><b>{C["rent"]}</b><em>{C["who"]}</em></div>
    <span class="prent__on">{C["on"]}</span>
  </header>
  <div class="prent__grid">{tiles}</div>
  <footer class="prent__foot">{C["foot"]}</footer>
</div>'''

def pdebt_scene(R=''):
    """Раздел «Аренды»: вкладка «С просрочкой» оставляет только должников."""
    C = {'ru': dict(title='Аренды', all='Все', late='С просрочкой', foot='Долг по парку',
                    cols=['Водитель', 'Машина', 'Просрочка', 'Долг'], none='—',
                    rows=[('Ерлан С.', '015 ADM 02', '4 дня', '39 625 ₸', 1),
                          ('Айбек Т.', '581 MRA 02', '1 день', '12 000 ₸', 1),
                          ('Данияр К.', '774 ABC 02', '', '0 ₸', 0),
                          ('Асхат Ж.', '348 KBA 02', '17 дней', '153 000 ₸', 1),
                          ('Марат О.', '902 LKM 02', '', '0 ₸', 0)]),
         'kk': dict(title='Жалдаулар', all='Барлығы', late='Мерзімі өткен', foot='Парк бойынша қарыз',
                    cols=['Жүргізуші', 'Көлік', 'Мерзімі өткен', 'Қарыз'], none='—',
                    rows=[('Ерлан С.', '015 ADM 02', '4 күн', '39 625 ₸', 1),
                          ('Айбек Т.', '581 MRA 02', '1 күн', '12 000 ₸', 1),
                          ('Данияр К.', '774 ABC 02', '', '0 ₸', 0),
                          ('Асхат Ж.', '348 KBA 02', '17 күн', '153 000 ₸', 1),
                          ('Марат О.', '902 LKM 02', '', '0 ₸', 0)])}[L]
    rows = ''.join(f'''<tr data-pdebt-row data-late="{l}" style="--i:{i}"><td>{html.escape(a)}</td>
      <td><span class="plate plate--sm">{b}</span></td>
      <td class="{"pdebt__late" if l else "pdebt__ok"}">{html.escape(c) if c else C["none"]}</td>
      <td class="{"neg" if l else ""}">{html.escape(d)}</td></tr>''' for i, (a, b, c, d, l) in enumerate(C['rows']))
    return f'''<div class="pdebt" data-pdebt data-tab="0" aria-hidden="true">
  <svg class="pdebt__cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
  <header class="pdebt__head"><b>{C["title"]}</b>
    <div class="pdebt__tabs">
      <button type="button" data-pdebt-tab="0" class="is-on">{C["all"]} <i>28</i></button>
      <button type="button" data-pdebt-tab="1">{C["late"]} <i>6</i></button>
    </div>
  </header>
  <table class="pdebt__table"><thead><tr>{''.join(f'<th>{html.escape(c)}</th>' for c in C['cols'])}</tr></thead>
    <tbody>{rows}</tbody></table>
  <footer class="pdebt__foot"><span>{C["foot"]}</span><b class="neg" data-pdebt-sum>214 300 ₸</b></footer>
</div>'''

def pcheck_scene(R=''):
    """Осмотр при выдаче: фото по чек-листу, потом осмотр уходит в карточку аренды."""
    C = {'ru': dict(title='Осмотр при выдаче', sub='015 ADM 02 · 12 мая, 12:08',
                    shots=['Зад', 'Правый борт', 'Колёса', 'Номер'],
                    checks=['Кузов без новых повреждений', 'Салон чистый', 'Шины и диски в норме', 'Документы в машине'],
                    km='Пробег при выдаче', kmv='84 320 км',
                    foot='Осмотр сохранён в карточке аренды · без замечаний'),
         'kk': dict(title='Бергендегі тексеру', sub='015 ADM 02 · 12 мамыр, 12:08',
                    shots=['Арты', 'Оң бүйір', 'Дөңгелектер', 'Нөмір'],
                    checks=['Шанақта жаңа зақым жоқ', 'Салон таза', 'Шиналар мен дискілер жақсы', 'Құжаттар көлікте'],
                    km='Бергендегі жүріс', kmv='84 320 км',
                    foot='Тексеру жалдау картасында сақталды · ескертусіз')}[L]
    pos = ['18% 62%', '72% 55%', '46% 86%', '16% 74%']
    zoom = ['175%', '190%', '320%', '340%']
    shots = ''.join(f'''<figure class="pcheck__shot" data-pcheck-shot style="--i:{i};--pos:{pos[i]};--zoom:{zoom[i]}">
      <span class="pcheck__flash"></span><figcaption>{html.escape(s)}</figcaption></figure>''' for i, s in enumerate(C['shots']))
    checks = ''.join(f'''<li data-pcheck-row style="--i:{i}"><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></i>{html.escape(c)}</li>''' for i, c in enumerate(C['checks']))
    return f'''<div class="pcheck" data-pcheck aria-hidden="true" style="--shot:url({R}assets/img/cam-car.png)">
  <header class="pcheck__head"><b>{C["title"]}</b><span>{C["sub"]}</span></header>
  <div class="pcheck__shots">{shots}</div>
  <ul class="pcheck__list">{checks}</ul>
  <div class="pcheck__km"><span>{C["km"]}</span><b>{C["kmv"]}</b></div>
  <footer class="pcheck__foot" data-pcheck-foot>{C["foot"]}</footer>
</div>'''

# ---------- схемы к статьям о рынке: HTML, оживают, когда figure.postvis получает is-in ----------
def nv(kind, head, inner, note=''):
    n = f'<p class="nv__note">{note}</p>' if note else ''
    h = f'<div class="nv nv--{kind}"><p class="nv__head">{head}</p>{inner}{n}</div>'
    # числа и ₸ не разрываются переносом строки
    h = re.sub(r'(\d) (?=\d{3}\b)', '\\1\u00a0', h)
    return re.sub(r'(\d) (₸|%|МРП|АЕК|млн|млрд)', '\\1\u00a0\\2', h)

def nv_arrow(d='r', label='', i=0):
    lb = f'<span>{label}</span>' if label else ''
    return f'<div class="nv-arr nv-arr--{d} nv-a" style="--i:{i}" aria-hidden="true"><i></i>{lb}</div>'

def nv_box(t, sub='', mod='', i=0, tag='div'):
    s = f'<small>{sub}</small>' if sub else ''
    return f'<{tag} class="nv-box nv-a{" nv-box--" + mod if mod else ""}" style="--i:{i}"><b>{t}</b>{s}</{tag}>'

def nv_outage(R=''):
    C = {'ru': dict(head='Сбой Яндекса 11 октября: заказы ушли к inDrive, а вопросы остались', note='Хронология по сообщениям СМИ, интервалы между точками условные',
                    steps=[('8–11 октября', 'По сообщениям СМИ, атаки на дата-центры Яндекса в России', ''),
                           ('11 октября', 'Яндекс Go, Лавка и «Яндекс Про» недоступны в Казахстане', 'key'),
                           ('11 октября', 'Заказы уходят в inDrive: спрос почти втрое выше, цены местами тоже', ''),
                           ('13 октября', 'АЗРК направляет inDrive предостережение о ценах', ''),
                           ('После сбоя', 'Вопрос про данные: Минцифры отвечает, депутаты просят проверку', ''),
                           ('Дальше', 'Серверы, устойчивость платформ и цены в час пик: решений пока нет', 'next')]),
         'kk': dict(head='Яндекстің 11 қазандағы іркілісі: тапсырыстар inDrive-қа кетті, сұрақтар қалды', note='Хронология БАҚ хабарламалары бойынша, нүктелер арасындағы аралық шартты',
                    steps=[('8–11 қазан', 'БАҚ хабарлауынша, Ресейдегі Яндекс дата-орталықтарына шабуыл', ''),
                           ('11 қазан', 'Яндекс Go, Лавка және «Яндекс Про» Қазақстанда қолжетімсіз', 'key'),
                           ('11 қазан', 'Тапсырыстар inDrive-қа ауысады: сұраныс үш есеге жуық өсті, баға да кей жерде', ''),
                           ('13 қазан', 'БДҚА inDrive-қа баға туралы ескерту жібереді', ''),
                           ('Іркілістен кейін', 'Деректер мәселесі: министрлік жауап береді, депутаттар тексеру сұрайды', ''),
                           ('Әрі қарай', 'Серверлер, платформалардың тұрақтылығы және қарбалас уақыттағы баға: шешім әлі жоқ', 'next')])}[L]
    li = ''.join(f'<li class="nv-a{" is-" + m if m else ""}" style="--i:{k}"><time>{d}</time><i aria-hidden="true"></i><span>{t}</span></li>' for k, (d, t, m) in enumerate(C['steps']))
    return nv('tl', C['head'], f'<ol class="nv-tl">{li}</ol>', C['note'])

def nv_admission(R=''):
    C = {'ru': dict(head='Что поручил премьер: проверка водителя до первого заказа', a='Водитель подаёт заявку в приложении', b='Платформа сверяет с реестром нарушений',
                    q='Лишение прав или много нарушений?', yes='да', no='нет', deny='Отказ в допуске', ok='Допуск к заказам', watch='Платформа следит за временем на линии',
                    side='Порог «много нарушений» в поручении не назван', legend='Пунктир: поручено 22 сентября, срок не назван'),
         'kk': dict(head='Премьер не тапсырды: алғашқы тапсырысқа дейін жүргізушіні тексеру', a='Жүргізуші қосымшада өтінім береді', b='Платформа бұзушылықтар тізілімімен салыстырады',
                    q='Құқығынан айырылған ба, бұзушылығы көп пе?', yes='иә', no='жоқ', deny='Жұмысқа рұқсат жоқ', ok='Тапсырыстарға рұқсат', watch='Платформа желідегі уақытты бақылайды',
                    side='Тапсырмада «көп бұзушылық» шегі аталмаған', legend='Пунктир: 22 қыркүйекте тапсырылды, мерзімі аталмаған')}[L]
    top = nv_box(C['a'], i=0) + nv_arrow('r', i=1) + nv_box(C['b'], mod='plan', i=2) + nv_arrow('r', i=3) + nv_box(C['q'], mod='q', i=4)
    fork = (f'<p class="nv-fl__side nv-a" style="--i:8">{C["side"]}</p>'
            f'<div class="nv-fl__br">{nv_arrow("d", C["yes"], 5)}{nv_box(C["deny"], mod="key", i=6)}</div>'
            f'<div class="nv-fl__br">{nv_arrow("d", C["no"], 5)}{nv_box(C["ok"], i=6)}{nv_arrow("d", "", 7)}{nv_box(C["watch"], mod="plan", i=8)}</div>')
    legend = f'<span class="nv-legend"><i></i>{C["legend"]}</span>'
    return nv('fl', C['head'], f'<div class="nv-fl__top">{top}</div><div class="nv-fl__fork">{fork}</div>', legend)

def nv_taxpaths(R=''):
    C = {'ru': dict(head='Три пути, три разных налога: что платит водитель, ИП и парк в 2026 году', bar='МРП 2026 = <b>4 325 ₸</b>: от него считаются лимиты, пороги и штрафы',
                    cards=[('Водитель на платформе', '4%', ['Без ИП и отчётов', 'Платформа удерживает 4% с поездки', 'Доход до 1,3 млн ₸ в месяц', 'Без наёмных работников'], '400 000 ₸ дохода: налог 16 000 ₸', 1),
                           ('ИП на общем режиме', '10 / 15%', ['Подоходный 10% до 230 000 МРП в год', '15% выше этого порога', 'НДС 16% при обороте выше 10 000 МРП'], '10 000 МРП это около 43 млн ₸ в год', 0),
                           ('Парк на упрощёнке', '2,6 млрд ₸', ['Лимит оборота 600 000 МРП', 'В запретном списке есть лизинг авто'], 'Аренда легковых авто: вопрос к бухгалтеру', 0)]),
         'kk': dict(head='Үш жол, үш түрлі салық: 2026 жылы жүргізуші, ЖК және парк не төлейді', bar='2026 жылғы АЕК = <b>4 325 ₸</b>: лимиттер, шектер және айыппұлдар осыдан есептеледі',
                    cards=[('Платформадағы жүргізуші', '4%', ['ЖК мен есептерсіз', 'Платформа сапардан 4% ұстайды', 'Табыс айына 1,3 млн ₸-ге дейін', 'Жалдамалы қызметкерсіз'], '400 000 ₸ табыс: салық 16 000 ₸', 1),
                           ('Жалпы режимдегі ЖК', '10 / 15%', ['Жылына 230 000 АЕК-ке дейін 10% табыс салығы', 'Бұл шектен жоғары 15%', 'Айналым 10 000 АЕК-тен асса, ҚҚС 16%'], '10 000 АЕК шамамен жылына 43 млн ₸', 0),
                           ('Оңайлатылған режимдегі парк', '2,6 млрд ₸', ['Айналым лимиті 600 000 АЕК', 'Тыйым тізімінде көлік лизингі бар'], 'Жеңіл көлікті жалға беру: бухгалтерге сұрақ', 0)])}[L]
    cards = ''.join(f'<div class="nv-card nv-a{" nv-card--key" if key else ""}" style="--i:{k}"><p class="nv-card__h">{h}</p><p class="nv-card__big">{big}</p><ul>{"".join(f"<li>{x}</li>" for x in lst)}</ul><p class="nv-card__foot">{foot}</p></div>'
                    for k, (h, big, lst, foot, key) in enumerate(C['cards']))
    return nv('tp', C['head'], f'<div class="nv-tp">{cards}</div><p class="nv-tp__bar nv-a" style="--i:3">{C["bar"]}</p>')

def nv_taxtree(R=''):
    C = {'ru': dict(head='Какой налог платит таксист: два вопроса решают всё', q1='Вы работаете один, без наёмных водителей?', q2='Доход через платформы до 300 МРП в месяц?', q2s='до 1,3 млн ₸',
                    yes='да', no='нет', a='4% с каждой поездки', as_='Платформа удерживает сама, отчётов нет, ИП открывать не нужно', b='Лимит превышен', bs='Режим нужно уточнить у бухгалтера',
                    c='ИП или ТОО: два режима', cs='Общий: 10% до 230 000 МРП в год, 15% выше. НДС 16%, если оборот выше 10 000 МРП, около 43 млн ₸.<br>Упрощёнка: лимит около 2,6 млрд ₸, «лизинг автомобилей» в запретном списке.',
                    note='МРП в 2026 году равен 4 325 тенге'),
         'kk': dict(head='Таксист қандай салық төлейді: бәрін екі сұрақ шешеді', q1='Жалғыз, жалдамалы жүргізушісіз жұмыс істейсіз бе?', q2='Платформалар арқылы табыс айына 300 АЕК-ке дейін бе?', q2s='1,3 млн ₸-ге дейін',
                    yes='иә', no='жоқ', a='Әр сапардан 4%', as_='Платформа өзі ұстайды, есеп жоқ, ЖК ашу қажет емес', b='Лимиттен асты', bs='Режимді бухгалтерден нақтылаңыз',
                    c='ЖК немесе ЖШС: екі режим', cs='Жалпы: жылына 230 000 АЕК-ке дейін 10%, одан жоғары 15%. Айналым 10 000 АЕК-тен асса, ҚҚС 16%, шамамен 43 млн ₸.<br>Оңайлатылған: лимит шамамен 2,6 млрд ₸, «автокөлік лизингі» тыйым тізімінде.',
                    note='2026 жылы АЕК 4 325 теңге')}[L]
    yes = (f'<div class="nv-tt__br">{nv_arrow("d", C["yes"], 1)}{nv_box(C["q2"], C["q2s"], "q", 2)}'
           f'<div class="nv-tt__out"><div class="nv-tt__br">{nv_arrow("d", C["yes"], 3)}{nv_box(C["a"], C["as_"], "key", 4)}</div>'
           f'<div class="nv-tt__br">{nv_arrow("d", C["no"], 3)}{nv_box(C["b"], C["bs"], "", 4)}</div></div></div>')
    no = f'<div class="nv-tt__br">{nv_arrow("d", C["no"], 1)}{nv_box(C["c"], C["cs"], "wide", 2)}</div>'
    return nv('tt', C['head'], f'{nv_box(C["q1"], "", "q nv-tt__root", 0)}<div class="nv-tt">{yes}{no}</div>', C['note'])

def nv_carrier(R=''):
    C = {'ru': dict(head='Перевозчик это тот, кто подал уведомление: парк, ИП или водитель', akim='Акимат', akims='Реестр перевозчиков и их автомобилей', up='уведомление и данные авто',
                    park='ИП или ТОО (таксопарк)', parks='Подал уведомление как перевозчик, может сдавать авто в аренду', rent='аренда авто', rents='ст. 26-1',
                    drv='Физлицо на платформе', drvs='Работает через приложение, подаёт своё уведомление', orders='заказы, ст. 26-2',
                    app='Приложение (диспетчерская служба)', apps='Передаёт заказы перевозчикам или напрямую водителям', note='Жёлтым выделены те, кого закон называет перевозчиком такси'),
         'kk': dict(head='Тасымалдаушы — хабарлама берген адам: парк, ЖК немесе жүргізуші', akim='Әкімдік', akims='Тасымалдаушылар мен олардың көліктерінің тізілімі', up='хабарлама және көлік деректері',
                    park='ЖК немесе ЖШС (таксопарк)', parks='Тасымалдаушы ретінде хабарлама берді, көлікті жалға бере алады', rent='көлікті жалға беру', rents='26-1-бап',
                    drv='Платформадағы жеке тұлға', drvs='Қосымша арқылы жұмыс істейді, өз хабарламасын береді', orders='тапсырыстар, 26-2-бап',
                    app='Қосымша (диспетчерлік қызмет)', apps='Тапсырыстарды тасымалдаушыларға немесе тікелей жүргізушілерге береді', note='Сарымен заң такси тасымалдаушысы деп атайтындар белгіленген')}[L]
    C['head'] = C['head'].replace(' — ', ': ')
    inner = (f'{nv_box(C["akim"], C["akims"], "", 0)}'
             f'<div class="nv-cr__ups">{nv_arrow("u", "", 3)}<span class="nv-a" style="--i:3">{C["up"]}</span>{nv_arrow("u", "", 3)}</div>'
             f'<div class="nv-cr__mid">{nv_box(C["park"], C["parks"], "key", 1)}{nv_arrow("r", C["rent"] + "<br>" + C["rents"], 2)}{nv_box(C["drv"], C["drvs"], "key", 1)}</div>'
             f'<div class="nv-cr__ups">{nv_arrow("u", "", 4)}<span class="nv-a" style="--i:4">{C["orders"]}</span>{nv_arrow("u", "", 4)}</div>'
             f'{nv_box(C["app"], C["apps"], "", 2)}')
    return nv('cr', C['head'], inner, C['note'])

def nv_fine(R=''):
    C = {'ru': dict(head='Штраф в 10 МРП: сколько это в тенге', y25='2025', y26='2026', mrp='МРП', d='+3 930 ₸ · +10%', mods_h='Что ещё меняет сумму',
                    mods=[('Скидка 50% при быстрой оплате', '21 625 ₸', 'действует'), ('Скидку для злостных нарушителей хотят отменить', '43 250 ₸', 'поддержано'), ('Повтор в течение года', '× кратно', 'штраф растёт')]),
         'kk': dict(head='10 АЕК айыппұл: теңгемен қанша', y25='2025', y26='2026', mrp='АЕК', d='+3 930 ₸ · +10%', mods_h='Соманы тағы не өзгертеді',
                    mods=[('Жылдам төлегенде 50% жеңілдік', '21 625 ₸', 'қолданыста'), ('Жүйелі бұзушыларға жеңілдікті алып тастау', '43 250 ₸', 'қолдау тапты'), ('Жыл ішінде қайталау', '× еселеп', 'айыппұл өседі')])}[L]
    rows = ''
    for k, (y, m, tot, w) in enumerate([(C['y25'], '3 932', 39320, 90.9), (C['y26'], '4 325', 43250, 100)]):
        rows += (f'<div class="nv-fn__row nv-a{" is-now" if k else ""}" style="--i:{k}"><span class="nv-fn__y">{y}</span>'
                 f'<div class="nv-fn__track"><div class="nv-fn__bar" style="--w:{w}%"><span>10 × {m} ₸</span></div></div>'
                 f'<b class="nv-fn__sum" data-count="{tot}" data-suffix=" ₸">{tot:,} ₸</b></div>').replace(',', ' ')
    mods = ''.join(f'<div class="nv-fn__mod nv-a" style="--i:{k + 3}"><small>{st}</small><b>{v}</b><span>{t}</span></div>' for k, (t, v, st) in enumerate(C['mods']))
    return nv('fn', C['head'], f'<div class="nv-fn">{rows}<p class="nv-fn__d nv-a" style="--i:2">{C["d"]}</p></div><p class="nv-fn__h">{C["mods_h"]}</p><div class="nv-fn__mods">{mods}</div>')

def nv_rhd(R=''):
    C = {'ru': dict(head='Запрет на праворульные: от ввоза в 2007 году до законопроекта для всех машин', note='Пунктир: пока только поручение',
                    steps=[('2007', 'Запрет на ввоз и регистрацию праворульных машин', ''), ('2024', 'Меморандум МВД, Минтранса, Яндекс Go и inDrive: платформы закрывают доступ', ''),
                           ('1 января 2025', 'Закон запрещает праворульные в такси, ответственность есть в КоАП', ''), ('Март 2026', 'Более 70 тысяч машин отключены от платформ', 'key'),
                           ('22 сентября 2026', 'МВД поручили законопроект о всех праворульных машинах в стране', 'plan')], big='70 000+'),
         'kk': dict(head='Оң рульді көліктерге тыйым: 2007 жылғы әкелуден барлық көлікке арналған заң жобасына дейін', note='Пунктир: әзірге тек тапсырма',
                    steps=[('2007', 'Оң рульді көліктерді әкелуге және тіркеуге тыйым', ''), ('2024', 'ІІМ, Көлік министрлігі, Яндекс Go және inDrive меморандумы: платформалар қолжетімділікті жабады', ''),
                           ('2025 жылғы 1 қаңтар', 'Заң таксиде оң рульді көліктерге тыйым салады, жауапкершілік ӘҚБтК-де бар', ''), ('2026 жылғы наурыз', '70 мыңнан астам көлік платформалардан ажыратылды', 'key'),
                           ('2026 жылғы 22 қыркүйек', 'ІІМ-ге елдегі барлық оң рульді көліктер туралы заң жобасы тапсырылды', 'plan')], big='70 000+')}[L]
    st = ''
    for k, (y, t, m) in enumerate(C['steps']):
        big = f'<b class="nv-st__big" data-count="70000" data-suffix="+">{C["big"]}</b>' if m == 'key' else ''
        st += f'<li class="nv-a{" is-" + m if m else ""}" style="--i:{k};--h:{k + 1}"><div class="nv-st__txt"><time>{y}</time>{big}<span>{t}</span></div><i aria-hidden="true"></i></li>'
    return nv('st', C['head'], f'<ol class="nv-st">{st}</ol>', C['note'])

def nv_roadmap(R=''):
    C = {'ru': dict(head='Что едет на дороги Казахстана: план на 2026–2028 годы', note='Жёлтым выделена главная проверка ближайших месяцев',
                    stops=[('23 июня 2026', 'Green SM в Алматы', 'Только VinFast VF 6, сотни машин на старте', ''), ('Зима 2026/27', 'Первая зима электротакси', 'Запас хода на морозе, нагрузка на зарядки', 'key'),
                           ('2027', 'Беспилотное такси', 'Первые коммерческие поездки, пилот в Астане через inDrive', ''), ('2028', 'Аэротакси', 'Первые коммерческие рейсы, закон подписан в июне', '')]),
         'kk': dict(head='Қазақстан жолдарына не келеді: 2026–2028 жылдар жоспары', note='Сарымен жақын айлардағы басты сынақ белгіленген',
                    stops=[('2026 жылғы 23 маусым', 'Green SM Алматыда', 'Тек VinFast VF 6, бастапқыда жүздеген көлік', ''), ('2026/27 қысы', 'Электр таксидің алғашқы қысы', 'Аяздағы жүру қоры, зарядтау стансаларына жүктеме', 'key'),
                           ('2027', 'Жүргізушісіз такси', 'Алғашқы коммерциялық сапарлар, Астанада inDrive арқылы пилот', ''), ('2028', 'Аэротакси', 'Алғашқы коммерциялық рейстер, заңға маусымда қол қойылды', '')])}[L]
    stops = ''.join(f'<li class="nv-a{" is-" + m if m else ""}" style="--i:{k + 1}"><i aria-hidden="true"></i><time>{d}</time><b>{t}</b><span>{s}</span></li>' for k, (d, t, s, m) in enumerate(C['stops']))
    car = '<svg class="nv-rd__car" viewBox="0 0 40 20" aria-hidden="true"><path d="M5 13c0-2 1-3 3-3.5l4-4.5c1-1 2-1.5 3.5-1.5h9c1.5 0 2.6.6 3.5 1.6l3.5 4.4c3 .4 5 1.5 5 3.5v2.5H5z" fill="#F0B100"/><path d="M14 6h5v4h-8zM21 6h4.5l3 4H21z" fill="#fff" opacity=".85"/><circle cx="12" cy="16" r="3" fill="#0D0D0D"/><circle cx="30" cy="16" r="3" fill="#0D0D0D"/></svg>'
    return nv('rd', C['head'], f'<div class="nv-rd"><div class="nv-rd__road nv-a" aria-hidden="true"><em></em>{car}</div><ol>{stops}</ol></div>', C['note'])

POST_SCENES = {'documents': pdocs_scene, 'rental': prent_scene, 'debts': pdebt_scene,
               'inspection': pcheck_scene, 'kaspi': lambda R='': bare(kaspi_scene()),
               'vehicle': lambda R='': bare(vehicle_scene()),
               'outage': nv_outage, 'admission': nv_admission, 'taxpaths': nv_taxpaths, 'taxtree': nv_taxtree,
               'carrier': nv_carrier, 'fine': nv_fine, 'rhd': nv_rhd, 'roadmap': nv_roadmap,
               'yandexpage': lambda R='': f'<img class="postshot" src="{R}assets/blog/yandex-pro-page.webp" alt="" loading="lazy" decoding="async">',
               'yandexints': lambda R='': f'<img class="postshot" src="{R}assets/blog/yandex-pro-ints.webp" alt="" loading="lazy" decoding="async">'}

def bare(h):
    """Сцены для страниц приходят в обёртке героя — в статье она не нужна."""
    h = h.strip()
    pre = '<div class="phero__vis" data-reveal="scale">'
    return h[len(pre):-6].strip() if h.startswith(pre) and h.endswith('</div>') else h


def phero(sec, crumbs, R, extra='', img=None, logo='', vis=''):
    lead = ''.join(f'<p class="lead">{inline(x)}</p>' for x in sec['paras'])
    if vis:
        shot = vis
    elif img:
        w, h = IMG_WH.get(img[0], (0, 0))
        dims = f' width="{w}" height="{h}"' if w else ''
        card = ' phero__vis--card' if img[0].startswith('cards/') else ''
        shot = f'<div class="phero__vis{card}" data-reveal="scale"><img src="{R}assets/{img[0]}"{dims} alt="{img[1]}" fetchpriority="high"></div>'
    else:
        shot = ''
    eb = eyebrow(sec)
    if logo and eb:
        eb = eb.replace('<p class="eyebrow">', f'<p class="eyebrow eyebrow--logo">{logo}', 1)
    return f'''<section class="phero{" phero--grid" if img or vis else ""}">
  <div class="hero__checks"></div>
  <div class="wrap">
    <div>
    <nav class="crumbs" aria-label="{T("crumbs")}">{crumbs}</nav>
    {eb}
    <h1>{inline(sec['title'])}</h1>
    {lead}
    <div class="hero__ctas" style="justify-content:flex-start;opacity:1;animation:none;margin-top:28px">
      <a class="btn btn--lg btn--yellow" href="#demo">{T("demo")} <svg><use href="#i-arrow"/></svg></a>
      <a class="btn btn--lg btn--ghost" href="{WA}" rel="noopener"><svg><use href="#i-wa"/></svg> {T("wa_btn")}</a>
    </div>{extra}
    </div>{shot}
  </div>
</section>'''

def int_logo(path, R):
    """Логотип сервиса в надзаголовке страницы интеграции."""
    if path != '/yandex/' and (not path.startswith('/integrations/') or path == '/integrations/'): return ''
    row = next((r for r in NAV_INTS if r[0] == path), None)
    return f'<img src="{R}{row[4]}" alt="" width="22" height="22" loading="lazy">' if row else ''

# ------------------------------------------------------------------ главная
def home():
    p = (BY_PATH_KK if L == 'kk' else BY_PATH)['/kk/' if L == 'kk' else '/']; R = rel(p['path'])
    S = {}
    for s in p['sections']:
        S.setdefault(s['type'], []).append(s)
    hero = S['hero'][0]
    words = strip_md(hero['title']).split(' ')
    h1 = ' '.join(words[:-1]) + ' <span class="hl">' + words[-1] + '</span>'
    trust = ''.join(f'<span><svg><use href="#i-check"/></svg> {x}</span>' for x in T("trust"))
    out = f'''<section class="hero">
  <div class="hero__checks"></div>
  <div class="wrap">
    <div class="hero__inner">
      <p class="hero__partner"><img src="{R}assets/img/int/yandexpro.svg" width="22" height="22" alt="{T("partner_alt")}"><span>{T("partner")}</span></p>
      <h1>{h1}</h1>
      <p class="lead">{inline(hero['paras'][0])}</p>
      <div class="hero__ctas">
        <a class="btn btn--lg btn--yellow" href="#demo">{T("demo")} <svg><use href="#i-arrow"/></svg></a>
      </div>
    </div>
    <div class="hero__stage">
      <picture class="hero__mock">
        <source media="(max-width: 760px)" srcset="{R}assets/img/hero-phone.webp" width="900" height="948">
        <img width="1536" height="1024" src="{R}assets/img/hero-tablet.webp" srcset="{R}assets/img/hero-tablet-960.webp 960w, {R}assets/img/hero-tablet.webp 1536w" sizes="(max-width: 1000px) 100vw, 920px" alt="{T("hero_alt")}" fetchpriority="high">
      </picture>
      <img class="hcard hcard--driver" src="{R}assets/img/hero-card-driver.webp" width="560" height="435" alt="" aria-hidden="true" loading="lazy">
      <img class="hcard hcard--rent" src="{R}assets/img/hero-card-rent.webp" width="560" height="435" alt="" aria-hidden="true" loading="lazy">
      <img class="hcard hcard--fine" src="{R}assets/img/hero-card-fine.webp" width="560" height="336" alt="" aria-hidden="true" loading="lazy">
      <img class="hcard hcard--inspection" src="{R}assets/img/hero-card-inspection.webp" width="560" height="418" alt="" aria-hidden="true" loading="lazy">
    </div>
  </div>
</section>
'''
    # cards: что вы получаете с первого дня
    c0 = S['cards'][0]
    out += f'<div class="metrics"><div class="wrap" data-stagger>' + ''.join(f'<div class="metric"><b>{inline(it["name"])}{badge(it)}</b><span>{inline(it["text"])}</span></div>' for it in c0['items']) + '</div></div>\n'
    # tools
    t = S['tools'][0]
    icons = ['i-user', 'i-car', 'i-wallet']
    tools = ''.join(f'<article class="tool"><i><svg><use href="#{icons[k]}"/></svg></i><h3>{inline(it["name"])}</h3><p>{inline(it["text"])}</p><ul class="checks checks--sm">' + ''.join(f'<li><i><svg><use href="#i-check"/></svg></i><span>{inline(c)}</span></li>' for c in it.get('checks', [])) + '</ul></article>' for k, it in enumerate(t['items']))
    out += f'<section class="section" id="tools"><div class="wrap">{head(t)}<div class="tools scroll-m" data-stagger>{tools}</div></div></section>\n'
    # text: история
    hist = S['text'][0]
    out += f'''<section class="section section--dark" id="story"><div class="wrap story"><div data-reveal="left">{eyebrow(hist)}<h2>{inline(hist['title'])}</h2></div><div class="story__body" data-reveal="right">{''.join(f'<p>{inline(x)}</p>' for x in hist['paras'])}<a class="link" href="{href("/perehod/", R)}">{T("perehod")} <svg><use href="#i-arrow"/></svg></a></div></div></section>
'''
    # promo 1: оплаты — live ledger
    pr = S['promo']
    p1 = pr[0]
    out += f'''<section class="section" id="debt">
  <div class="wrap debt">
    <div data-reveal="left">{eyebrow(p1)}<h2>{inline(p1['title'])}</h2><p class="lead" style="margin-top:18px">{inline(p1['paras'][0])}</p>{checks(p1['items'])}<a class="btn" href="#demo">{p1['button'] or T("demo")} <svg><use href="#i-arrow"/></svg></a></div>
    <div class="ledger" data-reveal="right">
      <div class="ledger__head"><b>{T("ledger_head")}</b><span><i></i> <em class="ledger__event">{T("ledger_live")}</em></span></div>
      <table><thead><tr>{''.join(f'<th>{c}</th>' for c in T("ledger_cols"))}</tr></thead><tbody></tbody></table>
      <div class="ledger__foot"><span>{T("ledger_foot")}</span><b>33 500 ₸</b></div>
    </div>
  </div>
</section>
'''
    # promo 2: приложение водителя
    p2 = pr[1]
    paras = ''.join(f'<p class="lead" style="margin-top:14px">{inline(x)}</p>' for x in p2['paras'])
    out += f'''<section class="section section--card" id="driver">
  <div class="wrap drv drv--rev">
    <div data-reveal="left">{eyebrow(p2)}<h2>{inline(p2['title'])}</h2>{paras}{checks(p2['items'], 'drv__list')}</div>
    {driver_app()}
  </div>
</section>
'''
    # promo 3: выкуп — drawn card; promo 4: штрафы — screenshot
    p3, p4, p5, p6, p7 = pr[2], pr[3], pr[4], pr[5], pr[6]
    out += f'''<section class="section" id="buyout">
  <div class="wrap promo">
    <div class="promo__vis" data-reveal="scale">
      <div class="buyplay" data-buyplay data-step="form" aria-hidden="true">
        <div class="bform">
          <header><b>{T("bc_form")}</b><span>Chevrolet Cobalt · 2022</span></header>
          <div class="bform__grid">
            {''.join(f'<label class="{"bform__wide" if i in (2, 3) else ""}"><span>{html.escape(k)}</span><i data-buy-field>{html.escape(v)}</i></label>' for i, (k, v) in enumerate(zip(T("bc_fields"), T("bc_vals"))))}
          </div>
          <div class="bform__btn" data-buy-create>{T("bc_create")}</div>
        </div>
        <svg class="buycur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v15.2l4.1-3.7 3.2 6.4 2.1-.9-3.2-6.3 5.6-.3z"/></svg>
        <div class="bcard">
          <div class="bcard__head"><span class="plate">015 ADM 02</span><b>Chevrolet Cobalt · 2022</b><em data-buy-type>{T("bc_setup")}</em></div>
          <div class="bcard__sum"><small>{T("bc_price")}</small><b>7 200 000 ₸</b></div>
          <div class="bcard__bar"><i data-buy-bar style="--p:0"></i></div>
          <div class="bcard__row"><div><small>{T("bc_saved")}</small><b class="pos" data-buy-saved>0 ₸</b></div><div><small>{T("bc_left")}</small><b data-buy-left>7 200 000 ₸</b></div><div><small>{T("bc_next")}</small><b data-buy-next>—</b></div></div>
          <div class="bcard__pay" data-buy-line>{T("bc_line")}</div>
          <div class="bcard__steps"><span data-buy-s0>{T("bc_steps")[0]}</span><span data-buy-s1>{T("bc_steps")[1]}</span><span data-buy-s2>{T("bc_steps")[2]}</span></div>
        </div>
        <div class="buyplay__toast"><i>✓</i><span>{T("bc_toast")}</span></div>
      </div>
    </div>
    <div data-reveal="right">{eyebrow(p3)}<h2>{inline(p3['title'])}</h2><p class="lead" style="margin-top:18px">{inline(p3['paras'][0])}</p>{checks(p3['items'])}<a class="link" href="{href("/features/buyout/", R)}">{T("more_buyout")} <svg><use href="#i-arrow"/></svg></a></div>
  </div>
</section>
<section class="section" id="yandex">
  <div class="wrap promo">
    <div data-reveal="left">{eyebrow(p5)}<h2>{inline(p5['title'])}</h2><p class="lead" style="margin-top:18px">{inline(p5['paras'][0])}</p>{checks(p5['items'])}<a class="btn" href="{href("/yandex/", R)}">{p5['button'] or T("more")} <svg><use href="#i-arrow"/></svg></a></div>
    {yandex_story()}
  </div>
</section>
<section class="section section--card" id="fines">
  <div class="wrap promo">
    <div data-reveal="left">{eyebrow(p4)}<h2>{inline(p4['title'])}</h2><p class="lead" style="margin-top:18px">{inline(p4['paras'][0])}</p>{checks(p4['items'])}<a class="link" href="{href("/features/fines/", R)}">{T("more_fines")} <svg><use href="#i-arrow"/></svg></a></div>
    {fines_scene(R)}
  </div>
</section>
<section class="section" id="tolls">
  <div class="wrap promo">
    <div data-reveal="left">{eyebrow(p7)}<h2>{inline(p7['title'])}</h2><p class="lead" style="margin-top:18px">{inline(p7['paras'][0])}</p>{checks(p7['items'])}</div>
    {tolls_story()}
  </div>
</section>
'''
    # table: было/стало
    tb = S['table'][0]
    out += f'<section class="section" id="shift"><div class="wrap">{head(tb, center=True)}{shift(tb)}</div></section>\n'
    # cards 2: всё, чем живёт таксопарк
    c1 = S['cards'][1]
    out += f'<section class="section section--card" id="features"><div class="wrap">{head(c1)}{scrollm(cards(c1, R, 4))}</div></section>\n'
    # cards 3: интеграции
    c2 = S['cards'][2]
    out += f'<section class="section" id="integrations"><div class="wrap">{head(c2)}{scrollm(ints(c2, R))}<p class="more" data-reveal><a class="link" href="{href("/integrations/", R)}">{T("all_ints")} <svg><use href="#i-arrow"/></svg></a></p></div></section>\n'
    # steps
    st = S['steps'][0]
    out += f'<section class="section section--card" id="start"><div class="wrap">{head(st, center=True)}{steps(st, R)}</div></section>\n'
    # quotes
    q = S['quotes'][0]
    out += f'<section class="section" id="reviews"><div class="wrap">{head(q)}{scrollm(quotes(q))}</div></section>\n'
    # text: цена
    pr_ = S['text'][1]
    pr_paras = ''.join('<p class="lead">' + inline(x) + '</p>' for x in pr_['paras'])
    out += f'<section class="section section--card" id="price"><div class="wrap price" data-reveal>{eyebrow(pr_)}<h2>{inline(pr_["title"])}</h2>{pr_paras}<a class="btn btn--lg btn--yellow" href="#demo">{T("price_btn")} <svg><use href="#i-arrow"/></svg></a></div></section>\n'
    # faq
    out += news_section(R)
    out += generic_section(S['faq'][0], R, False) + '\n'
    out += cta(S['cta'][0], R)
    desc = strip_md(hero['paras'][0])
    write(p['path'] + 'index.html', page(p, out, R, desc))

# ------------------------------------------------------------------ внутренние
def crumbs_for(p, R):
    path = ru_path(p['path'])
    parts = [f'<a href="{href("/", R)}">{T("home")}</a>']
    if path.startswith('/features/') and path != '/features/':
        parts.append(f'<a href="{href("/features/", R)}">{T("features")}</a>')
    if (path.startswith('/integrations/') and path != '/integrations/') or path == '/yandex/':
        parts.append(f'<a href="{href("/integrations/", R)}">{T("integrations")}</a>')
    short = T('crumb_short')
    feat = next((n for pp, n, _, _ in LIST_FEATURES if pp == path), '')
    if L == 'kk' and path in NAV_KK: feat = NAV_KK[path][0]
    name = (short.get(path) or feat or next((n for pp, n, _, _ in nav_ints() if pp == path), '') or strip_md(p['title']))
    parts.append(f'<b>{name}</b>')
    return '<span>/</span>'.join(parts)

def inner(p):
    global PAGE_EB, PAGE_RP
    R = rel(p['path'])
    rp = ru_path(p['path'])
    PAGE_RP = rp
    secs = p['sections']
    hero = next((s for s in secs if s['type'] == 'hero'), None)
    PAGE_EB = re.sub(r'<[^>]+>', '', inline(hero['eyebrow'])).strip() if hero and hero['eyebrow'] else ''
    if not PAGE_EB:
        PAGE_EB = {'/features/': T('features'), '/integrations/': T('integrations')}.get(rp, strip_md(p['title']).split(' — ')[0].split(':')[0])
    body = ''
    if hero:
        vis = {'/features/rentals/': rent_scene, '/features/drivers/': driver_scene, '/features/check/': drv_scene, '/features/vehicles/': vehicle_scene, '/features/finance/': finance_scene, '/features/fines/': lambda: fines_scene(R), '/features/documents/': documents_scene, '/features/investors/': investors_scene, '/features/buyout/': buyout_scene, '/features/shifts/': shifts_scene, '/features/analytics/': analytics_scene, '/features/leads/': leads_scene, '/features/settings/': settings_scene, '/kaspi-pay/': kaspi_scene, '/integrations/': hub_scene, '/integrations/egov/': egov_scene, '/integrations/erap/': erap_scene, '/integrations/debtors/': debtors_scene, '/integrations/blacklist/': blacklist_scene, '/integrations/wazzup/': wazzup_scene, '/integrations/wialon/': wialon_scene, '/integrations/ai/': ai_scene, '/perehod/': perehod_scene, '/yandex/': yandex_story}.get(rp)
        body += phero(hero, crumbs_for(p, R), R, img=None if vis else FEATURE_IMG.get(rp), logo=int_logo(rp, R), vis=vis() if vis else '')
        desc = strip_md(' '.join(hero['paras']))[:300]
    else:
        desc = strip_md(p['title'])
    alt = True
    for s in secs:
        if s['type'] == 'hero': continue
        if s['type'] == 'cards' and rp == '/integrations/':
            body += f'<section class="section{" section--card" if alt else ""}"><div class="wrap">{head(s)}{ints(s, R)}</div></section>'
        else:
            body += generic_section(s, R, alt)
        if rp == '/yandex/' and s['type'] == 'cards':
            # блок «Работа на долях» живёт только здесь (с главной убран, ход 8): контент и сцена те же, что были на главной
            hp = (BY_PATH_KK if L == 'kk' else BY_PATH)['/kk/' if L == 'kk' else '/']
            p6 = [x for x in hp['sections'] if x['type'] == 'promo'][5]
            body += f'''<section class="section section--card" id="share">
  <div class="wrap promo promo--rev">
    {share_story()}
    <div data-reveal="right">{eyebrow(p6)}<h2>{inline(p6['title'])}</h2><p class="lead" style="margin-top:18px">{inline(p6['paras'][0])}</p>{checks(p6['items'])}</div>
  </div>
</section>
'''
        if s['type'] != 'cta': alt = not alt
    if rp == '/features/' and not hero:
        # индекс возможностей: заголовок из первой секции
        first = secs[0]
        body = phero(dict(title=T('feat_index'), eyebrow=T('features'), paras=first['paras']), crumbs_for(p, R), R, vis=features_art(R)) + f'<section class="section section--card feat-index"><div class="wrap">{cards(first, R, 4)}</div></section>' + ''.join(generic_section(s, R, False) for s in secs[1:])
        desc = strip_md(' '.join(first['paras']))[:300]
    other = ''
    if (rp.startswith('/integrations/') and rp != '/integrations/') or rp == '/yandex/':
        links = ''.join(f'<a class="chip chip--logo" href="{href(pp, R)}"><img src="{R}{logo}" alt="" width="20" height="20" loading="lazy">{n}</a>'
                        for pp, n, _, logo in nav_ints() if pp != rp)
        other = f'<section class="section section--card others"><div class="wrap"><div class="sec-head"><div data-reveal><p class="eyebrow">{T("more_eb")}</p><h2>{T("other_ints")}</h2></div></div><div class="chips" data-reveal>{links}</div></div></section>'
        body = body.replace('<section class="section section--yellow cta"', other + '<section class="section section--yellow cta"', 1)
    other = ''
    if rp.startswith('/features/') and rp != '/features/':
        links = ''.join(f'<a class="chip" href="{href(pp, R)}"><svg><use href="#{i}"/></svg>{NAV_KK[pp][0] if L == "kk" and pp in NAV_KK else n}</a>' for pp, n, _, i in LIST_FEATURES if pp != rp)
        other = f'<section class="section section--card others"><div class="wrap"><div class="sec-head"><div data-reveal><p class="eyebrow">{T("more_eb")}</p><h2>{T("other_feats")}</h2></div></div><div class="chips" data-reveal>{links}</div></div></section>'
        body = body.replace('<section class="section section--yellow cta"', other + '<section class="section section--yellow cta"', 1)
    write(p['path'] + 'index.html', page(p, body, R, desc))
    PAGE_EB = ''

FAQ_GROUPS = [
 ('Цена и договор', [
  ("Сколько стоит Yume Fleet?", "Цена зависит от числа машин в парке: платите за те машины, что реально в работе, без пакетов «на вырост». Точную сумму называем на демо, когда понимаем размер парка. Для клиентов Yume Cloud цена не меняется."),
  ("Есть ли пробный период?", "Да. После регистрации парк работает бесплатно в пробном периоде, карта не нужна. За это время можно завести машины, водителей и аренды и посмотреть, как считается долг по дням."),
  ("Как заключается договор?", "Работаем по публичной оферте: вы принимаете её при регистрации, бумажный договор готовим по запросу. Оплата по счёту или картой, закрывающие документы отправляем на почту."),
  ("Что будет, если система не подойдёт?", "Выгружаете данные в Excel в любой момент и уходите. Привязки нет: ни штрафов за отказ, ни платы за выгрузку."),
 ]),
 ('Запуск и перенос', [
  ("Как быстро парк начнёт работать?", "Демо занимает 20 минут. Если решаете подключаться, данные переносим мы: машины, водителей, аренды и текущие долги. Обычно менеджер работает в системе уже на следующий день."),
  ("Кто переносит данные и из чего?", "Мы. Подходит Excel, Google Таблицы, выгрузка из 1С или другой системы. Перед запуском сверяем с вами долги, чтобы цифры в первый день совпали с вашими."),
  ("Нужно ли обучать сотрудников?", "Показываем систему на демо на примере парка вашего размера, потом отвечаем в WhatsApp. Интерфейс строится вокруг карточек машины, водителя и аренды, менеджеры осваивают его за день."),
  ("Можно ли вести несколько парков?", "Да. В одной компании несколько парков со своими машинами, ролями и правилами. Владелец видит всё, менеджер только свой парк."),
 ]),
 ('Водители и оплата', [
  ("Как водитель платит за аренду?", "Открывает ссылку в WhatsApp, видит долг по дням, выбирает дни и платит через Kaspi без комиссии. Входа и пароля нет, ссылка одна на весь срок аренды. Деньги зачисляются в ту же аренду автоматически."),
  ("Нужно ли водителю ставить приложение?", "Нет. Ссылка работает в браузере телефона. Приложение водителя с условиями аренды и напоминаниями о ТО и страховке дополняет её, но для оплаты не обязательно."),
  ("Как учитываются наличные и переводы?", "Менеджер отмечает их в карточке аренды, и долг пересчитывается сразу. В отчёте видно, какая часть пришла через Kaspi, а какая наличными."),
  ("Что с депозитом?", "Депозит хранится в карточке аренды отдельно от долга. При возврате машины из него можно удержать ущерб или штрафы, остаток вернуть. Вся история остаётся в карточке."),
  ("Как понять, кто должен и за какие дни?", "В списке должников у каждого водителя виден долг и число дней просрочки: 2 дня, 17 дней. Менеджер звонит по списку сверху вниз, а не ищет должников по таблицам."),
 ]),
 ('Штрафы и ущерб', [
  ("Как в систему попадают штрафы ПДД?", "Постановления приходят автоматически с протоколом и привязываются к водителю, который был за рулём в момент нарушения. Сумма добавляется к его долгу, менеджер видит срок скидки 50%."),
  ("А если за рулём был сменщик?", "Штраф садится на того, кто был на смене по графику. Если по времени неясно, штраф попадает менеджеру на разбор, а не теряется."),
  ("Как оформляется ущерб после ДТП?", "В карточке аренды фиксируются сумма, фото и акт. Водитель гасит её по графику рассрочки вместе с арендой, остаток видят и он, и менеджер."),
 ]),
 ('Выкуп, субаренда, лизинг', [
  ("Можно ли вести аренду под выкуп?", "Да. Стоимость машины фиксируется в договоре, часть каждой оплаты идёт в выкуп, видно, сколько накоплено и сколько осталось. Водитель видит это по своей ссылке."),
  ("Машины инвесторов и лизинг тоже здесь?", "Да. Для машины инвестора считается его доля, а сам инвестор видит свою машину по отдельной ссылке без данных водителей. Для лизинга хранится график платежей банку, и видно, покрывает ли аренда платёж."),
 ]),
 ('Данные и безопасность', [
  ("Кому принадлежат данные парка?", "Вам. Данные каждой компании изолированы, сотрудники видят только то, что разрешает роль. Выгрузка в Excel доступна в любой момент."),
  ("Как защищены данные?", "Доступ только по защищённому соединению, у каждого сотрудника свой логин и роль, действия пишутся в журнал. Резервные копии делаются ежедневно."),
 ]),
 ('Для клиентов Yume Cloud', [
  ("Я уже работаю в Yume Cloud. Что меняется?", "Данные переносим мы, цена остаётся прежней, всё, чем пользовались, остаётся. Добавляются выкуп, смены, субаренда, лизинг и путевые листы. Подробно на странице «Для клиентов Yume Cloud»."),
  ("Чем Yume Fleet отличается от Yume Cloud?", "Yume Cloud остаётся системой для проката инвентаря. Yume Fleet сделан только для таксопарков: своё ядро расчётов, карточки машины, водителя и аренды, штрафы ПДД, выкуп, субаренда и лизинг."),
 ]),
]
FAQ_ITEMS = [qa for _, qs in FAQ_GROUPS for qa in qs]

def load_faq_kk():
    """content/FAQ.kk.md: «## Группа», затем пары «Q: …» / «A: …»."""
    fn = os.path.join(ROOT, 'content', 'FAQ.kk.md')
    if not os.path.exists(fn): return []
    groups = []; q = None
    for line in open(fn, encoding='utf-8'):
        line = line.rstrip()
        if line.startswith('## '): groups.append((line[3:].strip(), [])); continue
        if line.startswith('Q: '): q = line[3:].strip(); continue
        if line.startswith('A: ') and q and groups: groups[-1][1].append((q, line[3:].strip())); q = None
    return groups

def faq_page():
    """Полный список вопросов. Не из CONTENT.md: главная берёт короткий набор."""
    path = '/kk/faq/' if L == 'kk' else '/faq/'
    R = rel(path)
    FAQ_GROUPS = load_faq_kk() if L == 'kk' else globals()['FAQ_GROUPS']
    if not FAQ_GROUPS: return
    items = ''.join(
        f'<div class="faq__group" id="faq-{k}"><h2>{html.escape(g)}</h2><div class="faq__list">' +
        ''.join(f'<div class="q"><button>{html.escape(q)}<i></i></button><div class="q__a"><div><p>{html.escape(a)}</p></div></div></div>' for q, a in qs) + '</div></div>'
        for k, (g, qs) in enumerate(FAQ_GROUPS, 1))
    toc = ''.join(f'<a class="chip" href="#faq-{k}">{html.escape(g)}</a>' for k, (g, _) in enumerate(FAQ_GROUPS, 1))
    body = f'''<section class="phero">
  <div class="hero__checks"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="{T("crumbs")}"><a href="{R}">{T("home")}</a><span>/</span><b>{T("faq")}</b></nav>
    <p class="eyebrow">FAQ</p>
    <h1>{T("faq_h1")}</h1>
    <p class="lead">{T("faq_page_lead")}</p>
    <div class="chips" style="margin-top:28px">{toc}</div>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap" style="max-width:860px">{items}</div></section>'''
    p = dict(path=path, title=T("faq"))
    write(path + 'index.html', page(p, body, R, T("faq_desc")))

def contacts():
    p = (BY_PATH_KK if L == 'kk' else BY_PATH)['/kk/contacts/' if L == 'kk' else '/contacts/']; R = rel(p['path']); hero = p['sections'][0]
    body = f'''<section class="phero">
  <div class="hero__checks"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="{T("crumbs")}"><a href="{href('/kk/', R) if L == 'kk' else R}">{T("home")}</a><span>/</span><b>{T("contacts")}</b></nav>
    {eyebrow(hero)}
    <h1>{inline(hero['title'])}</h1>
    <p class="lead">{inline(hero['paras'][0])}</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap contacts">
    <div class="ccards" data-stagger>
      <a class="ccard ccard--wa" href="{WA}?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20%D0%A5%D0%BE%D1%87%D1%83%20%D0%B4%D0%B5%D0%BC%D0%BE%20Yume%20Fleet" rel="noopener"><i><svg><use href="#i-wa"/></svg></i><div><small>{T("c_wa")}</small><b>{PHONE}</b><span>{T("c_wa_sub")}</span></div><svg class="ccard__arr"><use href="#i-arrow"/></svg></a>
      <a class="ccard" href="tel:+77051552524"><i><svg><use href="#i-phone"/></svg></i><div><small>{T("c_phone")}</small><b>{PHONE}</b><span>{T("c_phone_sub")}</span></div><svg class="ccard__arr"><use href="#i-arrow"/></svg></a>
      <a class="ccard" href="{INST}" rel="noopener"><i><svg><use href="#i-inst"/></svg></i><div><small>{T("c_inst")}</small><b>@yumefleet</b><span>{T("c_inst_sub")}</span></div><svg class="ccard__arr"><use href="#i-arrow"/></svg></a>
      <a class="ccard" href="{YT}" rel="noopener"><i><svg><use href="#i-yt"/></svg></i><div><small>{T("c_yt")}</small><b>@yumecloud</b><span>{T("c_yt_sub")}</span></div><svg class="ccard__arr"><use href="#i-arrow"/></svg></a>
    </div>
    <div class="contacts__form" data-reveal="right" id="demo">
      <h2 style="font-size:26px;margin-bottom:8px">{T("c_form_h")}</h2>
      <p class="lead" style="font-size:15px;margin-bottom:22px">{T("c_form_p")}</p>
      {form(R).replace(' data-reveal="right"', '')}
    </div>
  </div>
</section>'''
    write(p['path'] + 'index.html', page(p, body, R, strip_md(hero['paras'][0])))

def spasibo():
    """Страница после отправки заявки. Не индексируется и не попадает в карту сайта."""
    path = '/kk/spasibo/' if L == 'kk' else '/spasibo/'
    R = rel(path)
    p = dict(path=path, title=T("ty_title"))
    cards_html = ''.join(
        f'<a class="chip" href="{href("/" + href_, R)}"><svg><use href="#i-arrow"/></svg>{name}</a>'
        for name, href_ in T("ty_items"))
    body = f'''<section class="phero" style="min-height:62vh;display:grid;align-items:center">
  <div class="hero__checks"></div>
  <div class="wrap">
    <div style="max-width:720px">
      <p class="eyebrow">{T("ty_eyebrow")}</p>
      <h1>{T("ty_title")}</h1>
      <p class="lead" style="margin-top:18px">{T("ty_lead")}</p>
      <div class="hero__ctas" style="justify-content:flex-start;opacity:1;animation:none;margin-top:28px">
        <a class="btn btn--lg btn--yellow" href="{WA}" rel="noopener" data-ty-wa><svg><use href="#i-wa"/></svg> {T("wa_btn")}</a>
        <a class="btn btn--lg btn--ghost" href="{href('/kk/', R) if L == 'kk' else R}">{T("to_home")}</a>
      </div>
    </div>
  </div>
</section>
<section class="section section--card"><div class="wrap">
  <div class="sec-head"><div data-reveal><h2>{T("ty_next")}</h2></div></div>
  <div class="chips" data-reveal>{cards_html}</div>
</div></section>'''
    write(path + 'index.html', page(p, body, R, T("ty_desc"), noindex=True))

# ------------------------------------------------------------------ мини-лендинг /fleetshort/ (платный трафик)
FS_PAGE = parse(open(os.path.join(ROOT, 'content', 'FLEETSHORT.md'), encoding='utf-8').read())[0]

def fs_nav(R):
    """Минимальная шапка: логотип и одна кнопка, без меню."""
    return f'''<header class="nav nav--min">
  <div class="wrap">
    <a class="logo" href="{R}"><i><svg><use href="#mark"/></svg></i><span><b>yume</b><em>fleet</em></span></a>
    <div class="nav__actions"><a class="btn btn--sm btn--yellow" href="#demo">{T("demo")}</a></div>
  </div>
</header>'''

def fs_footer(R):
    """Десктоп: футер сайта без «Возможностей» и «Продукта» (владелец 02.11). Телефон: короткий подвал – телефон, WhatsApp, политика, ©."""
    sec = next(s for s in FS_PAGE['sections'] if s['type'] == 'footer')
    policy, copy = sec['paras'][0], sec['paras'][1]
    return footer(R, short=True) + f'''<footer class="fsfoot">
  <div class="wrap">
    <a class="logo logo--dark" href="{R}"><i><svg><use href="#mark"/></svg></i><span><b>yume</b><em>fleet</em></span></a>
    <nav class="fsfoot__links" aria-label="Контакты">
      <a href="tel:+77051552524">{PHONE}</a>
      <a href="{WA}" rel="noopener">WhatsApp</a>
      <a href="{href('/legal/privacy/', R)}">{policy}</a>
    </nav>
    <span class="fsfoot__copy">{copy}</span>
  </div>
</footer>
'''

# картинки владельца 02.11 вместо сцен (фон блока остаётся); у «Аренды» своей нет – там сцена
FS_IMGS = {'Оплата по ссылке Kaspi': ('kaspi', 1100, 982), 'Документы и подпись': ('docs', 1100, 1031), 'Штрафы ПДД': ('fines', 1100, 811),
           'Карточка машины': ('vehicle', 1100, 898), 'Карточка водителя': ('driver', 1100, 913), 'Аналитика': ('analytics', 1100, 739), 'Аренды': ('rent', 1100, 805)}

def fleetshort():
    """Все тексты – content/FLEETSHORT.md; с главной берутся только мокап героя и сцены."""
    p = dict(path='/fleetshort/', title=FS_PAGE['title']); R = rel(p['path'])
    own = {s['type']: s for s in FS_PAGE['sections']}
    hero = own['hero']
    words = strip_md(hero['title']).split(' ')
    h1 = ' '.join(words[:-1]) + ' <span class="hl">' + words[-1] + '</span>'
    # 1. первый экран: тот же мокап с карточками, что на главной
    out = f'''<section class="hero fshero">
  <div class="hero__checks"></div>
  <div class="wrap">
    <div class="hero__inner">
      <h1>{h1}</h1>
      <p class="lead">{inline(hero['paras'][0])}</p>
      <div class="hero__ctas">
        <a class="btn btn--lg btn--yellow" href="#demo">{hero['button'] or T("demo")} <svg><use href="#i-arrow"/></svg></a>
      </div>
      <p class="fsnote">{inline(hero['paras'][1])}</p>
    </div>
    <div class="hero__stage">
      <picture class="hero__mock">
        <source media="(max-width: 760px)" srcset="{R}assets/img/hero-phone.webp" width="900" height="948">
        <img width="1536" height="1024" src="{R}assets/img/hero-tablet.webp" srcset="{R}assets/img/hero-tablet-960.webp 960w, {R}assets/img/hero-tablet.webp 1536w" sizes="(max-width: 1000px) 100vw, 920px" alt="{T("hero_alt")}" fetchpriority="high">
      </picture>
      <img class="hcard hcard--driver" src="{R}assets/img/hero-card-driver.webp" width="560" height="435" alt="" aria-hidden="true" loading="lazy">
      <img class="hcard hcard--rent" src="{R}assets/img/hero-card-rent.webp" width="560" height="435" alt="" aria-hidden="true" loading="lazy">
      <img class="hcard hcard--fine" src="{R}assets/img/hero-card-fine.webp" width="560" height="336" alt="" aria-hidden="true" loading="lazy">
      <img class="hcard hcard--inspection" src="{R}assets/img/hero-card-inspection.webp" width="560" height="418" alt="" aria-hidden="true" loading="lazy">
    </div>
  </div>
</section>
'''
    # 2. три цифры
    stats = ''.join(f'<div class="fsstat"><b>{inline(it["name"])}</b><span>{inline(it["text"])}</span></div>' for it in own['stats']['items'])
    out += f'<div class="fsstats"><div class="wrap" data-stagger>{stats}</div></div>\n'
    # 3. операционка: 7 карточек интерфейса (блок «Что внутри» слит сюда 02.11)
    scenes = {'Аренды': rent_scene, 'Карточка машины': vehicle_scene, 'Карточка водителя': driver_scene, 'Оплата по ссылке Kaspi': kaspi_scene,
              'Документы и подпись': egov_scene, 'Штрафы ПДД': lambda: fines_scene(R), 'Аналитика': analytics_scene}
    ui = own['ui']
    blocks = ''
    for k, it in enumerate(ui['items']):
        name = strip_md(it['name'])
        img = FS_IMGS.get(name)
        vis = (f'<img class="fsui__img" src="{R}assets/img/fleetshort/{img[0]}.webp" width="{img[1]}" height="{img[2]}" alt="{html.escape(name)}" loading="lazy" decoding="async">'
               if img else bare(scenes[name]()))
        blocks += f'''<article class="fsui{" fsui--rev" if k % 2 else ""}" data-reveal>
        <div class="fsui__txt"><small>{k + 1:02d}</small><h3>{inline(it["name"])}</h3><p>{inline(it["text"])}</p></div>
        <div class="fsui__vis"><div class="fsui__stage">{vis}</div></div>
      </article>'''
    out += f'<section class="section section--card" id="ui"><div class="wrap"><div class="sec-head sec-head--center" data-reveal><div>{eyebrow(ui)}<h2>{inline(ui["title"])}</h2></div></div><div class="fsuis">{blocks}</div></div></section>\n'
    # 4. кнопка
    out += f'<div class="fsmid"><div class="wrap" data-reveal><a class="btn btn--lg btn--yellow" href="#demo">{T("demo")} <svg><use href="#i-arrow"/></svg></a></div></div>\n'
    # 5. запуск
    st = own['steps']
    out += f'<section class="section" id="start"><div class="wrap">{head(st, center=True)}{steps(st, R)}</div></section>\n'
    # 6. было и стало
    tb = own['table']
    out += f'<section class="section section--card" id="shift"><div class="wrap">{head(tb, center=True)}{shift(tb)}</div></section>\n'
    # 7. демо: без списка и строки WhatsApp, с чипом
    c = own['cta']
    chip = ''.join(f'<p class="fschip">{inline(it["text"])}</p>' for it in c['items'])
    out += f'''<section class="section section--yellow cta" id="demo">
  <div class="wrap">
    <div data-reveal="left">
      <p class="eyebrow" style="color:var(--ink)">{inline(c['eyebrow'])}</p>
      <h2>{html.escape(strip_md(c['title']))}</h2>
      <p class="lead" style="margin-top:18px;color:var(--ink);opacity:.8">{inline(c['paras'][0])}</p>
      {chip}
    </div>
    {form(R)}
  </div>
</section>'''
    doc = page(p, out, R, strip_md(hero['paras'][0]).replace('<br>', ' '), noindex=True, minimal=True)
    write(p['path'] + 'index.html', doc)

# ------------------------------------------------------------------ служебные
# ---------- юридические документы ----------
LEGAL = [
    ('privacy', 'Политика конфиденциальности', 'Какие данные собирает сайт и сервис Yume Fleet, зачем и как защищает.'),
    ('oferta', 'Публичная оферта', 'Публичная оферта ТОО «Yume.Cloud» на оказание электронных услуг: доступ к Yume Fleet, порядок оплаты, права и обязанности сторон.'),
    ('terms', 'Пользовательское соглашение', 'Условия использования сайта yumefleet.com и сервиса Yume Fleet.'),
    ('recurring', 'Рекуррентные платежи', 'Соглашение о регулярных списаниях с карты за подписку на Yume Fleet.'),
    ('refund', 'Отмена и возврат платежей', 'Правила отмены операций и возврата средств при оплате Yume Fleet картой.'),
    ('payment', 'Процедура оплаты', 'Как проходит оплата картой Visa и MasterCard и как защищены данные карты.'),
]
LEGAL_SHORT = {'privacy': 'Что собираем, зачем и как храним.', 'oferta': 'Условия договора с ТОО «Yume.Cloud».', 'terms': 'Правила пользования сайтом и сервисом.',
               'recurring': 'Как списывается подписка с карты.', 'refund': 'Когда и как вернуть платёж.', 'payment': 'Карты, безопасность, чеки.'}

def doc_page(path, title, desc, inner, parent=('/legal/', 'Документы'), updated='16 октября 2026'):
    R = rel(path)
    crumb = f'<a href="{R}">{T("home")}</a><span>/</span>' + (f'<a href="{href(parent[0], R)}">{parent[1]}</a><span>/</span>' if parent else '') + f'<b>{title}</b>'
    body = f"""<section class="phero">
  <div class="hero__checks"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="{T("crumbs")}">{crumb}</nav>
    <p class="eyebrow">Документы</p>
    <h1 style="font-size:clamp(30px,3.6vw,44px)">{title}</h1>
    <p class="lead">{('Редакция от ' + updated + '. ') if updated else ''}ТОО «Yume.Cloud», Республика Казахстан.</p>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap doc">{inner}</div></section>"""
    write(path + 'index.html', page(dict(path=path, title=title), body, R, desc))

def legal_pages():
    for key, title, desc in LEGAL:
        t = open(os.path.join(ROOT, 'legal-src', key + '.html'), encoding='utf-8').read()
        t = re.sub(r'^<h1>.*?</h1>\n?', '', t)
        doc_page(f'/legal/{key}/', title, desc, t, updated='22 октября 2026' if key == 'privacy' else '16 октября 2026')
    da = open(os.path.join(ROOT, 'legal-src', 'delete-account.html'), encoding='utf-8').read()
    doc_page('/delete-account/', 'Удаление аккаунта', 'Как удалить аккаунт в Yume Fleet и какие данные при этом удаляются.', da, parent=None, updated=None)
    # индекс
    R = rel('/legal/')
    cards = ''.join(f'<a class="card" href="{href("/legal/" + k + "/", R)}"><h3>{t}</h3><p>{LEGAL_SHORT[k]}</p><span class="link">Открыть <svg><use href="#i-arrow"/></svg></span></a>' for k, t, _ in LEGAL)
    cards += f'<a class="card" href="{href("/delete-account/", R)}"><h3>Удаление аккаунта</h3><p>Как запросить удаление и что остаётся у парка.</p><span class="link">Открыть <svg><use href="#i-arrow"/></svg></span></a>'
    body = f"""<section class="phero">
  <div class="hero__checks"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="{T("crumbs")}"><a href="{R}">{T("home")}</a><span>/</span><b>Документы</b></nav>
    <p class="eyebrow">Документы</p>
    <h1>Договор, оплата и данные</h1>
    <p class="lead">Сервис Yume Fleet предоставляет ТОО «Yume.Cloud», БИН 240240013582. Все документы в действующей редакции.</p>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="cards legal-cards" data-stagger>{cards}</div></div></section>"""
    write('/legal/index.html', page(dict(path='/legal/', title='Документы'), body, R, 'Публичная оферта, пользовательское соглашение, политика конфиденциальности и правила оплаты Yume Fleet.'))

# ---------- блог ----------
MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря']
def ru_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day} {T("months")[d.month - 1]} {d.year}'

def md_inline(t, R):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    def link(m):
        ext = ' rel="noopener"' if m.group(2).startswith('http') else ''
        return f'<a href="{href(m.group(2), R)}"{ext}>{m.group(1)}</a>'
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)
    return t

def post_vis(inner, cap, R):
    """Визуал внутри статьи: сцена шире колонки текста, под ней подпись."""
    figcap = f'<figcaption>{md_inline(cap, R)}</figcaption>' if cap else ''
    return f'<figure class="postvis" data-reveal="scale"><div class="postvis__stage">{inner}</div>{figcap}</figure>'

def md_to_html(md, R):
    out, para, lst, tbl = [], [], None, None
    def flush():
        nonlocal para, lst, tbl
        if para: out.append('<p>' + md_inline(' '.join(para), R) + '</p>'); para = []
        if lst: out.append('<ul>' + ''.join(f'<li>{md_inline(x, R)}</li>' for x in lst) + '</ul>'); lst = None
        if tbl:
            head, *rows = tbl
            out.append('<div class="doc__table"><table><thead><tr>' + ''.join(f'<th>{md_inline(c, R)}</th>' for c in head) + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{md_inline(c, R)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>')
            tbl = None
    for line in md.split('\n'):
        ln = line.rstrip()
        if not ln: flush(); continue
        if ln.startswith('|'):
            if para or lst: flush()
            cells = [c.strip() for c in ln.strip('|').split('|')]
            if not all(set(c) <= set('-: ') for c in cells): tbl = (tbl or []) + [cells]
            continue
        if tbl: flush()
        if ln.startswith('## '): flush(); out.append(f'<h2>{md_inline(ln[3:], R)}</h2>'); continue
        if ln.startswith('### '): flush(); out.append(f'<h3>{md_inline(ln[4:], R)}</h3>'); continue
        if ln.startswith('::'):
            flush()
            name, _, cap = ln[2:].partition('::')
            fn = POST_SCENES.get(name.strip())
            if fn: out.append(post_vis(fn(R), cap.strip(), R))
            continue
        if ln.startswith('- '):
            if para: flush()
            lst = (lst or []) + [ln[2:]]; continue
        if lst: flush()
        para.append(ln)
    flush()
    return '\n'.join(out)

_POSTS = {}
def blog_posts():
    if L in _POSTS: return _POSTS[L]
    posts = []
    d = os.path.join(ROOT, 'content', 'blog' + ('.kk' if L == 'kk' else ''))
    if not os.path.isdir(d): _POSTS[L] = []; return []
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.md'): continue
        raw = open(os.path.join(d, fn), encoding='utf-8').read()
        meta, body = {}, []
        lines = raw.split('\n'); i = 0
        while i < len(lines) and ':' in lines[i] and not lines[i].startswith('#'):
            k, _, v = lines[i].partition(':'); meta[k.strip()] = v.strip(); i += 1
        posts.append(dict(slug=fn[:-3], title=meta['Заголовок'], date=meta['Дата'], cat=meta.get('Рубрика', ''), lead=meta['Лид'], body='\n'.join(lines[i:]).strip()))
    posts.sort(key=lambda x: x['date'], reverse=True)
    _POSTS[L] = posts
    return posts

def post_cover(x, R, sizes='(max-width: 760px) 86vw, 380px', eager=False):
    if not os.path.exists(os.path.join(ROOT, 'assets', 'blog', x['slug'] + '.webp')): return ''
    b = f'{R}assets/blog/{x["slug"]}'
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return f'<img class="post__img" src="{b}.webp" srcset="{b}-600.webp 600w, {b}.webp 1200w" sizes="{sizes}" width="1200" height="675" alt=""{load}>'

def search_text(x):
    """Заголовок, рубрика, лид и текст статьи без разметки, в нижнем регистре: по нему ищет поиск блога."""
    body = '\n'.join(l for l in x['body'].split('\n') if not l.startswith('::'))
    body = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', body)
    t = ' '.join([x['title'], x['cat'], x['lead'], re.sub(r'[#*]+', ' ', body)])
    return re.sub(r'\s+', ' ', t).lower().replace('ё', 'е').strip()

def post_card(x, R, q=False, sizes='(max-width: 760px) 86vw, 380px', eager=False):
    dq = f' data-q="{html.escape(search_text(x))}" data-cat="{html.escape(x["cat"])}"' if q else ''
    d = datetime.date.fromisoformat(x['date'])
    return (f'<a class="post"{dq} href="{href("/blog/" + x["slug"] + "/", R)}">{post_cover(x, R, sizes, eager)}'
            f'<span class="post__day" aria-hidden="true"><b>{d.day}</b>{T("months")[d.month - 1]}</span>'
            f'<div class="post__body"><div class="post__meta"><span class="post__cat">{html.escape(x["cat"])}</span>'
            f'<time datetime="{x["date"]}">{ru_date(x["date"])}</time></div><h3>{html.escape(x["title"])}</h3><p>{html.escape(x["lead"])}</p>'
            f'<span class="link">{T("read")} <svg><use href="#i-arrow"/></svg></span></div></a>')

def plural(n, forms):
    if n % 10 == 1 and n % 100 != 11: return forms[0]
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14: return forms[1]
    return forms[2]

def news_section(R):
    cards = ''.join(post_card(x, R) for x in blog_posts()[:3])
    if not cards: return ''
    return f"""<section class="section" id="news"><div class="wrap">
  <div class="sec-head sec-head--row" data-reveal><div><p class="eyebrow">{T("blog")}</p><h2>{T("blog_h1")}</h2></div><a class="btn btn--ghost" href="{href('/blog/', R)}">{T("blog_all")} <svg><use href="#i-arrow"/></svg></a></div>
  <div class="posts scroll-m" data-stagger>{cards}</div>
</div></section>
"""

def blog_pages():
    posts = blog_posts()
    if not posts: return
    base = '/kk/blog/' if L == 'kk' else '/blog/'
    R = rel(base)
    mat = lambda n: f'{n} {plural(n, T("blog_mat"))}'
    cover = post_card(posts[0], R, True, '(max-width: 760px) 100vw, 680px', True)
    pair = ''.join(post_card(x, R, True, '(max-width: 760px) 100vw, 590px') for x in posts[1:3])
    months = {}
    for x in posts[3:]: months.setdefault(x['date'][:7], []).append(x)
    rows = ''
    for ym, xs in months.items():
        y, m = ym.split('-')
        rows += (f'<div class="mag-group" data-group><div class="mag-month"><h2>{T("months_nom")[int(m) - 1]} {y}</h2><span>{mat(len(xs))}</span></div>'
                 f'<div class="mag-rows">{"".join(post_card(x, R, True, "(max-width: 760px) 34vw, 300px") for x in xs)}</div></div>')
    cats = {}
    for x in posts: cats[x['cat']] = cats.get(x['cat'], 0) + 1
    tabs = f'<button type="button" class="mag-tab is-on" data-blog-cat="" aria-pressed="true">{T("blog_every")} <span>{len(posts)}</span></button>' + ''.join(
        f'<button type="button" class="mag-tab" data-blog-cat="{html.escape(c)}" aria-pressed="false">{html.escape(c)} <span>{n}</span></button>' for c, n in cats.items())
    body = f"""<section class="phero mag-head">
  <div class="hero__checks"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="{T("crumbs")}"><a href="{R}">{T("home")}</a><span>/</span><b>{T("blog")}</b></nav>
    <div class="mag-head__row">
      <div><p class="eyebrow">{T("blog")} · {mat(len(posts))}</p><h1>{T("blog_h1")}</h1></div>
      <p class="lead">{T("blog_lead")}</p>
    </div>
    <div class="mag-bar">
      <div class="mag-tabs" role="group" aria-label="{T("blog_cats")}">{tabs}</div>
      <div class="bsearch" role="search">
        <label class="bsearch__field"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><input type="search" data-blog-q aria-label="{T("blog_q")}" placeholder="{T("blog_q_ph")}" autocomplete="off" enterkeyhint="search"></label>
      </div>
    </div>
  </div>
</section>
<section class="section mag"><div class="wrap">
  <div class="mag-group mag-cover" data-group>{cover}</div>
  <div class="mag-group mag-pair" data-group>{pair}</div>
  {rows}
  <p class="bsearch__none" data-blog-none role="status" hidden>{T("blog_none")}</p>
</div></section>"""
    write(base + 'index.html', page(dict(path=base, title=T("blog")), body, R, T("blog_desc")))
    for x in posts:
        path = f'{base}{x["slug"]}/'; R = rel(path)
        rest = [y for y in posts if y is not x]
        rest = ([y for y in rest if y['cat'] == x['cat']] + [y for y in rest if y['cat'] != x['cat']])[:4]
        others = ''.join(f'<a class="chip" href="{href("/blog/" + y["slug"] + "/", R)}">{html.escape(y["title"])}</a>' for y in rest)
        body = f"""<section class="phero">
  <div class="hero__checks"></div>
  <div class="wrap" style="max-width:860px">
    <nav class="crumbs" aria-label="{T("crumbs")}"><a href="{R}">{T("home")}</a><span>/</span><a href="{href('/blog/', R)}">{T("blog")}</a><span>/</span><b>{html.escape(x['cat'])}</b></nav>
    <p class="eyebrow">{html.escape(x['cat'])} · <time datetime="{x['date']}">{ru_date(x['date'])}</time></p>
    <h1 style="font-size:clamp(30px,3.6vw,44px)">{html.escape(x['title'])}</h1>
    <p class="lead">{html.escape(x['lead'])}</p>
    {('<div class="post__hero" data-reveal="scale">' + post_cover(x, R, '(max-width: 900px) 100vw, 860px', eager=True) + '</div>') if post_cover(x, R) else ''}
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap doc"><article>{md_to_html(x['body'], R)}</article>
<div class="post__more"><p class="eyebrow">{T("blog_more")}</p><div class="chips">{others}</div></div></div></section>
{cta(dict(title=T('cta_default'), paras=[T('cta_lead')]), R)}"""
        write(path + 'index.html', page(dict(path=path, title=x['title']), body, R, x['lead']))

def write(path, content):
    full = os.path.join(ROOT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(content)
    print('wrote', path)

def service():
    today = datetime.date.today().isoformat()
    paths = [p['path'] for p in PAGES] + [p['path'] for p in PAGES_KK] + ['/faq/', '/legal/', '/delete-account/'] + (['/kk/faq/'] if os.path.exists(os.path.join(ROOT, 'content', 'FAQ.kk.md')) else []) + (['/kk/blog/'] + ['/kk/blog/%s/' % f[:-3] for f in sorted(os.listdir(os.path.join(ROOT, 'content', 'blog.kk'))) if f.endswith('.md')] if os.path.isdir(os.path.join(ROOT, 'content', 'blog.kk')) else []) + ['/legal/%s/' % k for k, *_ in LEGAL] + ['/blog/'] + ['/blog/%s/' % x['slug'] for x in blog_posts()]
    urls = ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{"1.0" if u == "/" else "0.8"}</priority></url>\n' for u in paths)
    write('/sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write('/robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    p404 = dict(path='/404.html', title=T("t404"))
    body = f'''<section class="phero" style="min-height:70vh;display:grid;align-items:center"><div class="hero__checks"></div><div class="wrap"><p class="eyebrow">404</p><h1>{T("h404")}</h1><p class="lead">{T("p404")}</p><div class="hero__ctas" style="justify-content:flex-start;opacity:1;animation:none;margin-top:28px"><a class="btn btn--lg btn--yellow" href="./">{T("to_home")} <svg><use href="#i-arrow"/></svg></a><a class="btn btn--lg btn--ghost" href="features/">{T("features")}</a></div></div></section>'''
    write('/404.html', page(p404, body, './', T("t404") + '.'))
    write('/.nojekyll', '')

home()
for p in PAGES:
    if p['path'] in ('/', '/contacts/'): continue
    KEEP_TAGS = p['path'] == '/perehod/'
    inner(p)
KEEP_TAGS = False
contacts()
faq_page()
legal_pages()
blog_pages()
spasibo()
fleetshort()
service()
L = 'kk'
home()
for p in PAGES_KK:
    if p['path'] in ('/kk/', '/kk/contacts/'): continue
    KEEP_TAGS = p['path'] == '/kk/perehod/'
    inner(p)
KEEP_TAGS = False
contacts()
faq_page()
blog_pages()
spasibo()
