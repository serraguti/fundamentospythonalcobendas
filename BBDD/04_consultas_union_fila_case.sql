#Mostrar el apellido, su trabajo y salario de 
#todas las personas que están en la bbdd
select APELLIDO, OFICIO, SALARIO from emp
union 
select APELLIDO, FUNCION, SALARIO from plantilla 
union
select APELLIDO, ESPECIALIDAD, SALARIO from doctor;
#Si no queremos eliminar repetidos debemos utilizar union all 
select APELLIDO, OFICIO, SALARIO from emp
union all
select APELLIDO, OFICIO, SALARIO from emp;
#Tambien podemos realizar filtros sobre las consultas
#Quiero mostrar estos datos pero solo de aquellas 
#personas que cobren más de 300000
select APELLIDO, OFICIO as TRABAJO, SALARIO from emp
where SALARIO > 300000
union 
select APELLIDO, FUNCION, SALARIO from plantilla
where SALARIO > 300000
union
select APELLIDO, ESPECIALIDAD, SALARIO from doctor
where SALARIO > 300000;




