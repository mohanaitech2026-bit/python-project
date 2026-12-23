create table marks(
roll_no int,
s_name varchar(50),
lang_mks int check(lang_mks between 0 and 100),
eng_mks int check(eng_mks between 0 and 100),
sub_1 int check(sub_1 between 0 and 100),
sub_2 int check(sub_2 between 0 and 100),
sub_3 int check(sub_3 between 0 and 100),
sub_4 int check(sub_4 between 0 and 100)
)

insert into marks (roll_no,s_name,lang_mks,eng_mks,sub_1,sub_2,sub_3,sub_4)
values(1010,'raj',89,97,98,99,86,95),
(1026,'kiran',67,62,72,86,72,62),
(1042,'anand',78,87,92,82,72,76),
(1250,'vijaya',46,58,86,92,72,62),
(5212,'manoj',86,56,62,86,52,64),
(3622,'ram',72,86,72,62,87,76),
(1947,'kumar',98,98,99,100,97,99)

Describe table marks
