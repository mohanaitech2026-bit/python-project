create table customer(
id int,
customer_name varchar(50),
country varchar(50),
salary int
) 

insert into customer (id, customer_name, country, salary)
values (1, 'sumanth', 'india', '500'), (2, 'kisan', 'usa', '400'), (3, 'gagan', 'germany', '300'),
(4, 'mohan', 'india', '100');

select * from customer