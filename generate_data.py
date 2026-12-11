"""Generate synthetic CSV files and a MySQL seed script. No external dependencies."""
from pathlib import Path
import csv
import random
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parent
rng = random.Random(42)
first = ['Amit','Riya','Rahul','Ananya','Arjun','Sneha','Sayan','Priya','Rohan','Diya','Anik','Isha','Neha']
last = ['Das','Sen','Roy','Pal','Ghosh']
departments = [(x,) for x in ['CSE','AIML','ECE']]
courses = [(1,'Database Systems',4),(2,'Python Programming',3),(3,'Data Structures',4),(4,'Machine Learning',4),(5,'Digital Electronics',3),(6,'Computer Networks',3)]
students=[]; enrollments=[]; attendance=[]; results=[]
for i in range(1,66):
    dept = departments[(i-1)%3][0]
    students.append((i,first[(i-1)%13]+' '+last[(i-1)//13],f'student{i:03}@example.com',dept))
    # Two courses per student, chosen from the six available courses.
    ability = rng.randint(35,95)
    for cid in rng.sample(range(1,7),2):
        eid=len(enrollments)+1
        enrollments.append((eid,i,cid))
        results.append((eid,eid,max(0,min(100,ability+rng.randint(-12,12)))))
        probability = rng.uniform(.55,.98)
        for day in range(10):
            attendance.append((len(attendance)+1,eid,str(date(2026,9,1)+timedelta(days=day)), 'Present' if rng.random()<probability else 'Absent'))
tables = {'departments':(['department'],departments),'students':(['student_id','name','email','department'],students),'courses':(['course_id','course_name','credits'],courses),'enrollments':(['enrollment_id','student_id','course_id'],enrollments),'attendance':(['attendance_id','enrollment_id','attendance_date','status'],attendance),'results':(['result_id','enrollment_id','marks'],results)}
def literal(v):
    return str(v) if isinstance(v,int) else "'"+v.replace("'","''")+"'"
def main():
    (ROOT/'data').mkdir(exist_ok=True)
    sql=['-- Run once on a fresh academic_lite database.','USE academic_lite;','START TRANSACTION;']
    for table,(columns,rows) in tables.items():
        with (ROOT/'data'/f'{table}.csv').open('w',newline='',encoding='utf-8') as f:
            writer=csv.writer(f); writer.writerow(columns); writer.writerows(rows)
        sql.append(f"INSERT INTO {table} ({','.join(columns)}) VALUES\n"+',\n'.join('('+','.join(map(literal,row))+')' for row in rows)+';')
    sql.append('COMMIT;')
    (ROOT/'seed.sql').write_text('\n'.join(sql)+'\n',encoding='utf-8')
if __name__=='__main__': main()
