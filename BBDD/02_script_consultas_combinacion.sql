#Mostrar el número de empleados de la tabla emp
select COUNT(*) as NUMEROREGISTROS from emp;
select COUNT(APELLIDO) as NUMEROREGISTROS from emp;
#Podemos combinar varias funciones en una misma consulta
#Mostrar el número de empleados, la máxima fecha de alta
#y el mínimo salario de los empleados
select COUNT(*) as NUMEROEMPLEADOS
, MAX(FECHA_ALT) as MAXFECHA
, MIN(SALARIO) as MINIMOSALARIO from emp;
#contar el número de personas que realizan cada oficio.
select COUNT(*) as PERSONAS, OFICIO
from emp 
group by OFICIO;
#mostrar el minimo salario, maximo salario de los doctores
#por especialidad
select min(SALARIO) as MINIMOSALARIO
, max(SALARIO) as MAXIMOSALARIO, ESPECIALIDAD
from DOCTOR 
group by ESPECIALIDAD;
#Por supuesto, podemos agrupar por más de un campo.
#mostrar el número de personas por cada oficio y departamento
select count(*) as PERSONAS, OFICIO, DEPT_NO
from emp 
group by OFICIO, DEPT_NO;
#Contar el número de empleados por cada oficio.
#Solamente queremos los del departamento 20 y 30
select count(*) as PERSONAS, OFICIO
from emp
where DEPT_NO in (10, 20)
group by OFICIO;
#Contar el número de empleados por cada oficio.
#Solo queremos los ANALISTAS Y DIRECTORES
select count(*) as PERSONAS, OFICIO
from emp
group by OFICIO;














