"""Streamlit interface: forms, navigation and academic reports."""
import streamlit as st
import mysql.connector
from datetime import date
from db_connection import Database
import queries as q

st.set_page_config(page_title='Academic Management', page_icon='🎓', layout='wide')
st.title('Student Academic Management & Analytics')
with st.sidebar:
    st.header('Database connection')
    with st.form('connection'):
        host=st.text_input('Host','127.0.0.1')
        user=st.text_input('Username','root')
        password=st.text_input('Password',type='password')
        if st.form_submit_button('Connect'):
            config=dict(host=host,user=user,password=password,database='academic_lite',port=3306)
            try:
                Database(config).read('SELECT 1')
                st.session_state.config=config
            except mysql.connector.Error as exc:
                st.session_state.pop('config',None)
                st.error(str(exc))
    if 'config' not in st.session_state:
        st.info('Run database.sql and seed.sql in MySQL Workbench first.')
        st.stop()
    st.success('Connection configured')
    page=st.radio('Navigation',['Dashboard','Students','Courses','Enrollment','Attendance','Results','Analytics'])
    if st.button('Disconnect'):
        del st.session_state.config
        st.rerun()
db=Database(st.session_state.config)

def write(sql,params):
    """Execute a parameterized write and report the outcome."""
    try:
        db.run(sql,params)
        st.success('Saved successfully.')
    except mysql.connector.Error as exc:
        st.error(str(exc))

def show(df):
    st.dataframe(df,hide_index=True,use_container_width=True)
    st.download_button('Download CSV',df.to_csv(index=False),file_name='report.csv',key=f'csv_{show.counter}')
    show.counter += 1

show.counter = 0

def choose(df,key,label,display):
    """Show readable labels while returning the database primary key."""
    if df.empty:
        st.info('Add the required records first.')
        return None
    labels={int(row[key]):display(row) for _,row in df.iterrows()}
    return st.selectbox(label,list(labels),format_func=labels.get)

try:
    # Each page uses SQL for retrieval and calculations.
    if page=='Dashboard':
        stats=db.read('''SELECT (SELECT COUNT(*) FROM students) AS students,(SELECT COUNT(*) FROM courses) AS courses,(SELECT AVG(marks) FROM results) AS marks,(SELECT 100*AVG(status='Present') FROM attendance) AS attendance''').iloc[0]
        cols=st.columns(4)
        for col,label,value in zip(cols,['Students','Courses','Average marks','Attendance %'],stats):
            col.metric(label,'N/A' if value is None else f'{float(value):.1f}' if label in ['Average marks','Attendance %'] else int(value))
        st.subheader('Department performance')
        data=db.read(q.DEPARTMENTS)
        if not data.empty: st.bar_chart(data.set_index('department'))
        st.subheader('Course enrollment')
        show(db.read('SELECT c.course_name,COUNT(e.enrollment_id) AS students FROM courses c LEFT JOIN enrollments e USING(course_id) GROUP BY c.course_id,c.course_name'))
    elif page=='Students':
        action=st.radio('Action',['Add','Edit','Delete'],horizontal=True)
        students=db.read('SELECT * FROM students ORDER BY name')
        sid=None if action=='Add' else choose(students,'student_id','Student',lambda r:f"{r['name']} ({r['email']})")
        if action=='Add' or sid is not None:
            old={} if sid is None else students[students.student_id==sid].iloc[0].to_dict()
            with st.form('student'):
                if action!='Delete':
                    name=st.text_input('Name',old.get('name','')); email=st.text_input('Email',old.get('email','')); dept=st.selectbox('Department',['CSE','AIML','ECE'],index=['CSE','AIML','ECE'].index(old.get('department','CSE')))
                else: confirm=st.checkbox('Confirm deletion of student and related academic records')
                if st.form_submit_button(action):
                    if action=='Delete':
                        if confirm: write('DELETE FROM students WHERE student_id=%s',(sid,))
                        else: st.warning('Confirmation required.')
                    elif not all(x.strip() for x in (name,email,dept)) or '@' not in email: st.warning('Enter valid details.')
                    elif action=='Add': write('INSERT INTO students(name,email,department) VALUES (%s,%s,%s)',(name.strip(),email.strip(),dept.strip()))
                    else: write('UPDATE students SET name=%s,email=%s,department=%s WHERE student_id=%s',(name.strip(),email.strip(),dept.strip(),sid))
        search=st.text_input('Search name or department')
        show(db.read('SELECT * FROM students WHERE name LIKE %s OR department LIKE %s ORDER BY name',(f'%{search}%',f'%{search}%')))
    elif page=='Courses':
        action=st.radio('Action',['Add','Edit','Delete'],horizontal=True)
        courses=db.read('SELECT * FROM courses ORDER BY course_name')
        cid=None if action=='Add' else choose(courses,'course_id','Course',lambda r:r['course_name'])
        if action=='Add' or cid is not None:
            old={} if cid is None else courses[courses.course_id==cid].iloc[0].to_dict()
            with st.form('course'):
                if action!='Delete':
                    name=st.text_input('Course name',old.get('course_name','')); credits=st.number_input('Credits',1,10,int(old.get('credits',3)))
                else: confirm=st.checkbox('Confirm deletion of course and related academic records')
                if st.form_submit_button(action):
                    if action=='Delete':
                        if confirm: write('DELETE FROM courses WHERE course_id=%s',(cid,))
                        else: st.warning('Confirmation required.')
                    elif not name.strip(): st.warning('Enter course name.')
                    elif action=='Add': write('INSERT INTO courses(course_name,credits) VALUES (%s,%s)',(name.strip(),credits))
                    else: write('UPDATE courses SET course_name=%s,credits=%s WHERE course_id=%s',(name.strip(),credits,cid))
        show(db.read('SELECT * FROM courses'))
    elif page=='Enrollment':
        sid=choose(db.read('SELECT * FROM students'),'student_id','Student',lambda r:f"{r['name']} ({r['email']})")
        cid=choose(db.read('SELECT * FROM courses'),'course_id','Course',lambda r:r['course_name'])
        if sid is not None and cid is not None and st.button('Enroll'): write('INSERT INTO enrollments(student_id,course_id) VALUES (%s,%s)',(sid,cid))
        show(db.read(q.ENROLLMENTS))
    elif page in ['Attendance','Results']:
        eid=choose(db.read(q.ENROLLMENTS),'enrollment_id','Enrollment',lambda r:f"{r['name']} — {r['course_name']} (#{r['enrollment_id']})")
        if eid is not None:
            with st.form('record'):
                if page=='Attendance':
                    day=st.date_input('Date',date.today(),max_value=date.today()); status=st.radio('Status',['Present','Absent'])
                else: marks=st.number_input('Marks out of 100',0.0,100.0,step=1.0)
                if st.form_submit_button('Save record'):
                    if page=='Attendance': write('INSERT INTO attendance(enrollment_id,attendance_date,status) VALUES (%s,%s,%s) ON DUPLICATE KEY UPDATE status=%s',(eid,day,status,status))
                    else: write('INSERT INTO results(enrollment_id,marks) VALUES (%s,%s) ON DUPLICATE KEY UPDATE marks=%s',(eid,marks,marks))
        show(db.read(q.ATTENDANCE if page=='Attendance' else q.RESULTS))
    else:
        st.subheader('Student ranking'); show(db.read(q.RANKING))
        st.subheader('Low attendance (below 75%)'); show(db.read('SELECT * FROM ('+q.ATTENDANCE+') a WHERE attendance_pct < 75'))
        st.subheader('Failed course results (below 40)'); show(db.read('SELECT * FROM ('+q.RESULTS+') r WHERE marks < 40'))
        st.subheader('Above-average students'); show(db.read('SELECT s.name, AVG(r.marks) AS average_marks FROM students s JOIN enrollments e USING(student_id) JOIN results r USING(enrollment_id) GROUP BY s.student_id,s.name HAVING AVG(r.marks) > (SELECT AVG(marks) FROM results)'))
except mysql.connector.Error as exc:
    st.error(f'Database error: {exc}')
