create table sem(
id int,
first_name varchar(50),
score int,
)

insert into sem(id, first_name, score)
values(1, 'mohan', 200), (2, 'shreyas', 300), (3, 'sumanth', 400), (4, 'patela', 500)

select * 
from sem
Where score>=300