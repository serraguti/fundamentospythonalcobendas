use hospital;
#insertar un departamento de informatica 
#en alcobendas con el id 50
#tenemos todos los datos
insert into dept values (50, 'INFORMATICA', 'ALCOBENDAS');
#Crear un nuevo departamento con id 60 en TOLEDO,
#todavía no se que vamos a hacer con él
#consulta con solo dos columnas
insert into dept (DEPT_NO, LOC)
values (60, 'TOLEDO');
select * from dept;
#crear una tabla a partir de un select
create table deptnuevos 
select * from dept;
select * from deptnuevos;
insert into deptnuevos 
select * from dept;
#queremos insertar un nuevo departamento
#en gijon de rrhh.  Generamos el siguiente número
#disponible
select max(DEPT_NO) + 1 from dept;
insert into dept values 
((select max(DEPT_NO) + 1 from dept), 'RRHH', 'GIJON');

select * from dept;
delete from dept where DEPT_NO in (50,60);

delete from emp where DEPT_NO=
(select DEPT_NO from dept where LOC='MURCIA');

update emp set SALARIO=SALARIO + 1
where DEPT_NO=10;
select * from emp;

update emp set SALARIO=
(select SALARIO from emp where apellido='sala MYSQL')
where apellido='arroyo MYSQL';

update emp set SALARIO=SALARIO + 1
where DEPT_NO=
(select DEPT_NO from dept where LOC='MURCIA');



