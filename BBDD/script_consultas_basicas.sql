#Comentario de base de datos
select * from dept;
select DEPT_NO, DNOMBRE, LOC from dept;

#podemos ordenar los datos de la tabla mediante order by
select * from emp order by apellido;
#descendente
select * from emp order by apellido desc;
#ordenar por mas de un campo, por oficio y dentro por apellido
select * from emp order by oficio, apellido;

#quiero mostrar todos los empleados del departamento 10
select * from emp where DEPT_NO=10;
#mostrar los empleados con oficio DIRECTOR
select * from emp where OFICIO='DIRECTOR';
#mostrar los empleados que se dieron de alta despues 1995
select * from emp where FECHA_ALT > '1995/12/31';
#mostrar los empleados que NO son del departamento 10
select * from emp where DEPT_NO <> 10;


