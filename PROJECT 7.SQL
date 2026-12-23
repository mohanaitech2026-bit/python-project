create table seem(
id int,
first_name varchar(50),
score int,
country varchar(50)
)

insert into seem(id, first_name, score, country)
values(1, 'mohan', 200, 'germany'), (2, 'shreyas', 300, 'usa'), 
(3, 'sumanth', 400, 'germany'), (4, 'patela', 500, 'usa')

select * 
from seem
Where country='germany' and score>300