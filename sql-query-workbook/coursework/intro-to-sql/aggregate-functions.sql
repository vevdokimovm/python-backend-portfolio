select avg(visit_amount) as avg_amount
from talons;

select avg(visit_amount) as avg_amount
from talons
where doctor_num in (2, 3);

select MAX(cabinet_num) as max_cabinet
from doctors;

select distinct COUNT(*) as count_docs
from doctors;

select SUM(visit_amount) as sum_amount_2023
from talons
where YEAR(visit_time) = 2023;

select YEAR(visit_time) as year
from talons;

select * from talons;

select doctor_num, sum(visit_amount) as sum_amount
from talons
group by doctor_num;

select spec, count(*) as count_docs
from doctors
group by spec;

select oms_num, sum(visit_amount) as sum_visit
from talons
group by oms_num;

select sex, count(sex)
from patients
group by sex;

select * from patients;

select sex, count(sex) as count_patients
from patients
where year(birth_date) > 1970
group by sex;
-- having year(birth_date) > 1970;

select doctor_num, sum(visit_amount) as sum_amount
from talons
group by doctor_num;

select doctor_num, sum(visit_amount) as sum_amount
from talons
-- where sum(visit_amount) > 2000
group by doctor_num
having sum(visit_amount) > 2000;

select doctor_num
from talons
group by doctor_num
having count(*) > 1;