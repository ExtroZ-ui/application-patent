CREATE TABLE IF NOT EXISTS roadmap_items (
    position integer PRIMARY KEY CHECK (position > 0),
    title text NOT NULL,
    recommendation text NOT NULL,
    days_from_entry integer CHECK (days_from_entry BETWEEN 0 AND 3650),
    deadline_note text,
    countries text[] NOT NULL,
    exclude_specialists boolean NOT NULL DEFAULT true,
    exclude_participants boolean NOT NULL DEFAULT true,
    documents text[] NOT NULL DEFAULT '{}',
    CHECK (num_nonnulls(days_from_entry, deadline_note) = 1)
);

-- Начальный набор только в пустую таблицу
INSERT INTO roadmap_items
    (position, title, recommendation, days_from_entry, deadline_note, countries, documents)
SELECT pos, heading, description, days, note,
       ARRAY['Азербайджан','Молдова','Таджикистан','Узбекистан','Украина'], docs
FROM (VALUES
    (1, 'Внести первый авансовый платёж НДФЛ',
     'Оплатите первый месяц действия патента. Сохраните банковское подтверждение оплаты.',
     NULL, 'До подачи заявления', ARRAY[]::text[]),
    (2, 'Подать заявление и документы',
     'Подайте заявление и комплект документов в подразделение МВД или ПВС МВД по месту пребывания.',
     30, NULL, ARRAY['Заявление о выдаче патента в одном экземпляре с цветной фотографией 3 × 4 см',
     'Паспорт иностранного гражданина или другой признаваемый в РФ документ, удостоверяющий личность']),
    (3, 'Получить патент и проверить данные',
     'Обратитесь за готовым патентом. Сверьте написание имени, фамилии и другие персональные данные с паспортом.',
     45, NULL, ARRAY['Документ, удостоверяющий личность','Банковское подтверждение первого платежа НДФЛ'])
) AS seed(pos, heading, description, days, note, docs)
WHERE NOT EXISTS (SELECT 1 FROM roadmap_items)
ON CONFLICT DO NOTHING;
