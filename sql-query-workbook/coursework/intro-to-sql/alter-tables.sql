SELECT * FROM patients;
         
ALTER TABLE patients
  ADD card_num INT;

ALTER TABLE patients
  ADD area_num TINYINT;
  
ALTER TABLE patients
  ADD FOREIGN KEY (area_num) REFERENCES med_area(area_num);
  
-- ALTER TABLE patients
--   ADD PRIMARY KEY (oms_num);

select *
from patients
where full_name like 'Быкова%';

ALTER TABLE patients
  ADD COLUMN id INT AUTO_INCREMENT PRIMARY KEY;
  
DELETE FROM patients
WHERE id > 3;

select * from patients
order by sex asc;

UPDATE patients
  SET 
    card_num = 1677,
    area_num = 2
  WHERE full_name = 'Быкова Светлана Ивановна';
  
UPDATE patients
SET card_num = 1677, area_num = 2
WHERE full_name = 'Иванов Сергей Эдуардович';

UPDATE patients
SET card_num = 2678, area_num = 3
WHERE id = 3;

select * from med_area;

INSERT INTO med_area (area_address)
VALUES ('ул. Вавилова');

DESCRIBE med_area;
DESCRIBE doctors;
DESCRIBE patients;

UPDATE patients
SET card_num = 2345
WHERE id = 2;

UPDATE patients
SET card_num = 5623
WHERE id = 1;

select * from patients;
select * from doctors;
select * from med_area;

explain 
select * from patients;

describe patients;

describe talons;

ALTER TABLE patients ADD UNIQUE (oms_num);

INSERT INTO doctors (doctor_name, spec, cabinet_num)
VALUES('Вахтин Петр Семенович', 'терапевт', 11);

INSERT INTO doctors (doctor_name, cabinet_num)
VALUES('Мурзина Наталья Сергеевна', 16);

select * from doctors;
select * from med_area;
select * from patients;
select * from talons;

INSERT INTO patients (full_name, sex, birth_date, oms_num, card_num, area_num)
VALUES 
  ('Скрипкина Надежда Константиновна', 'ж', '1965-06-23', 47327844534, 1677, 2),
  ('Чусов Виктор Петрович', 'м', '1978-09-01', 36327844534, 235, 3),
  ('Калинина Юлия Васильевна', 'ж', '1995-03-15', 78327844534, 3265, 1);
  
INSERT INTO talons (doctor_num, oms_num, visit_time)
VALUES
(1, 3224584531, '2025-08-23'),
(2, 78327844534, '2025-09-12'),
(3, 78327844534, '2025-07-01'),
(2, 45320544731, '2025-12-12'),
(1, 47327844534, '2025-11-08');

UPDATE doctors
SET spec = 'невролог'
WHERE doctor_num = 3;

UPDATE doctors
SET spec = 'кардиолог'
WHERE doctor_num = 1;

UPDATE doctors
SET spec = 'терапевт'
WHERE doctor_num = 2;

UPDATE doctors
SET cabinet_num = 14
WHERE doctor_name = 'Жуков Василий Петрович';

INSERT INTO med_area (area_address)
VALUES
  ('ул. Ленина'),
  ('ул. Рижская');
  
UPDATE med_area
SET area_address = CONCAT('г. Москва, ', area_address);

DELETE FROM talons
WHERE doctor_num = 2;

SELECT DISTINCT visit_time FROM talons;

SELECT * FROM doctors
WHERE (cabinet_num = 21 OR cabinet_num = 11)
AND NOT spec = 'терапевт';

select * 
from patients
where birth_date >= '1980-01-01';

select *
from doctors
where cabinet_num between 10 and 20;

select doctor_name
from doctors
where spec in('терапевт', 'кардиолог', 'окулист');

select *
from doctors
where doctor_name like "А%" or
	  doctor_name like "В%" or
      doctor_name like "М%";
      
select 5 from doctors;
select 'Привет' from doctors;
      
select * from doctors;

select full_name, oms_num, YEAR(CURDATE()) - YEAR(birth_date) AS age
from patients;

INSERT INTO doctors (doctor_name, cabinet_num)
VALUES ('Андрейченко Петр Иванович', 35);

select doctor_num, doctor_name, IF(spec IS NULL, 'Не заполнена', spec) as spec
from doctors;

select UPPER(doctor_name) as up_full_name
from doctors;

ALTER TABLE talons
ADD visit_amount DECIMAL(10, 2);

UPDATE talons
SET visit_amount = 1500;

select * from talons;

SELECT COALESCE(null, 'Привет');
SELECT COALESCE(null, null);
SELECT COALESCE(null);
SELECT COALESCE(null, null, 'Привет', null, 'Пока');

SELECT * FROM patients
ORDER BY sex ASC;

SELECT full_name, sex, birth_date
FROM patients
ORDER BY 2, 3 DESC;

SELECT *
FROM patients
ORDER BY sex ASC, birth_date ASC;

UPDATE talons
  SET visit_amount = 0.9 * visit_amount
  WHERE doctor_num = 3;
  
select * from doctors;

select spec from doctors
order by spec ASC;

select spec
from doctors
order by spec desc;

select *
from patients
order by area_num asc, birth_date desc;

select * from talons
order by visit_time
limit 3;

select *
from doctors
limit 2;

select * 
from patients
order by birth_date desc
limit 3;

UPDATE talons
  SET visit_time = '2023-08-19', doctor_num = 3
  WHERE oms_num = 47327844534;
  
UPDATE talons
  SET visit_time = '2024-08-18'
  WHERE oms_num = 3224584531;
  
UPDATE talons
  SET visit_time = '2023-08-22'
  WHERE oms_num = 78327844534;
  
INSERT INTO talons(doctor_num, oms_num, visit_time, visit_amount)
  VALUES
    (1, 36327844534, '2023-08-21', 1500),
    (2, 48324544531, '2024-08-17', 1500),
    (1, 45320544731, '2023-08-18', 1500);

select * from talons;

update talons
set visit_amount = 1350
where id = 5;
