from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
from tkinter import PhotoImage
import smtplib
import random
import sqlite3


a=Tk()
d=str(random.randint(0000,9999))
send_adress="varsinimanoharan2@gmail.com"
sender_pwd="dsjw yiug ddmp iojk"
usermail="varshiniharesh@gmail.com"
server=smtplib.SMTP('smtp.gmail.com',587)
server.starttls()
server.login(send_adress,sender_pwd)
msg="subject: regarding to otp"
msg1="your otp is{}".format(d)
msg2=msg+msg1

con=sqlite3.connect('t1.db')
cur=con.cursor()
cur.execute('create table if not exists tab1(mail text,user text,pass int)')
con1=sqlite3.connect('t2.db')
cur1=con1.cursor()
cur1.execute('create table if not exists tab2(pid int,pname text,pimage text,price int,quantity int,lc int default 0,dlc int default 0 )')
cur1.execute('create table if not exists orders(pid int,name text,quantity int,phone int,adress text)')

global fp

def resh(i1,i2,i3,i4,i5):
    j1=i1.get()
    j2=i2.get()
    j4=i4.get()
    j5=i5.get()
    cur1.execute('insert into tab2(pid,pname,pimage,price,quantity)values(?,?,?,?,?)',(j1,j2,i3,j4,j5))
    con1.commit()
    cur1.execute('select * from tab2')
    o=cur1.fetchall()
    print(o)

def lik(lkw,lbs,pidd):
    print(pidd)
    cur1.execute('update tab2 set lc=lc+1 where pid=?',(pidd,))
    con1.commit()
    cur1.execute('select lc from tab2 where pid=?',(pidd,))
    lcd=cur1.fetchone()
    lkw.config(text=lcd)
    lbs.config(state=DISABLED)

def dlik(dlk,dls,pid1):
    cur1.execute('update tab2 set dlc=dlc+1 where pid=?',(pid1,))
    con1.commit()
    cur1.execute('select dlc from tab2 where pid=?',(pid1,))
    dlcd=cur1.fetchone()
    dlk.config(text=dlcd)
    dls.config(state=DISABLED)

def order(k1,o1,o2,o3,o4,o5,dt2):
    if k1==o1:
        cur1.execute('insert into orders(pid,name,quantity,phone,adress)values(?,?,?,?,?)',(o5,o2,o3,o4,k1,))
        cur1.execute('update tab2 set quantity=quantity-? where pid=?',(o3,o5,))
        con1.commit()
        messagebox.showinfo("sucess","Order placed")
        cur1.execute('select quantity from tab2 where pid=?',(o5,))
        navs=cur1.fetchone()[0]
        dt2.config(text=f"Availabe stock is:{navs} ")
    else:
        print("Adress and confirm adress not same")
    
        

def buy(ppid,dt1):
    s=Tk()
    s1=Label(s,bg='red',fg='white',text='Name')
    s1.place(x=100,y=100)
    t1=Entry(s)
    t1.place(x=200,y=100)
    s2=Label(s,bg='red',fg='white',text='Quantity')
    s2.place(x=100,y=150)
    t2=Entry(s)
    t2.place(x=200,y=150)
    s3=Label(s,bg='red',fg='white',text='Phone no')
    s3.place(x=100,y=200)
    t3=Entry(s)
    t3.place(x=200,y=200)
    s4=Label(s,bg='red',fg='white',text='Delivery adress')
    s4.place(x=100,y=250)
    t4=Entry(s)
    t4.place(x=200,y=250)
    s5=Label(s,bg='red',fg='white',text='Confirm adress')
    s5.place(x=100,y=300)
    t5=Entry(s)
    t5.place(x=200,y=300)
    bt=Button(s,bg='blue',fg='white',text='confirm order',command=lambda:order(t4.get(),t5.get(),t1.get(),t2.get(),t3.get(),ppid,dt1))
    bt.place(x=150,y=350)


def userdashboard():
    cur1.execute('select rowid,* from tab2')
    datas=cur1.fetchall()
    print(datas)
    ud=Toplevel()
    for i in datas:
        fr=Frame(ud,highlightbackground='purple',highlightthickness=5)
        fr.pack(fill=X)
        datal2=Label(fr,bg='yellow',fg='blue',font=('calibri',15),text=i[2])
        datal2.pack()
        ph1=PhotoImage(file=i[3])
        pg1=ph1.subsample(8,8)
        h1=Label(fr,image=pg1)
        h1.image=pg1
        h1.pack()
        datal4=Label(fr,font=('calibri',20),text=f"Price is:${i[4]}")    
        datal4.pack()
        datal5=Label(fr,font=('calibri',20),text=f"Available stock is:{i[5]}")
        datal5.pack()
        bu=Button(fr,bg='green',fg='white',text='Likes')
        bu.pack(side=LEFT,anchor='w',padx=15)
        lc=Label(fr,text=i[6])
        lc.pack(side=LEFT)
        bu1=Button(fr,bg='red',fg='white',text='Dislikes')
        bu1.pack(side=LEFT,anchor='w')
        dlc=Label(fr,text=i[7])
        dlc.pack(side=LEFT)
        bu2=Button(fr,bg='blue',fg='white',text='Buy now',command=lambda pid=i[1],dt=datal5:buy(pid,dt))
        bu2.pack(anchor='e')
        bu.config(command=lambda pid=i[1],ls=lc,btu=bu:lik(ls,btu,pid))
        bu1.config(command=lambda ppid=i[1],dls=dlc,dbu=bu1:dlik(dls,dbu,ppid))


def mano(pids,inc1,gt):
    cur1.execute('update tab2 set quantity=quantity+? where pid=?',(inc1,pids,))
    con1.commit()
    cur1.execute('select quantity from tab2 where pid=?',(pids,))
    avst=cur1.fetchone()
    print(avst)
    #avsh.config(text=f"Availabe stock is:{avst} ")
    lb=Label(gt,text=avst)
    lb.pack()


def fun(k,h):
    global fp
    if k.get()=='admin' and h.get()=='12345':
        cur1.execute('select pid from tab2')
        rowiddata=cur1.fetchall()
        print(rowiddata)
        f=Toplevel()
        def yaal():
            global fp 
            fp=filedialog.askopenfilename(filetypes=[('png','*.png')])
            ph=PhotoImage(file=fp)
            pg=ph.subsample(10,10)
            h=Label(f,image=pg)
            h.image=pg
            h.place(x=250,y=200)

            
            
        l6=Label(f,bg='red',fg='white',text='P id')
        l6.place(x=100,y=100)
        e7=Entry(f)
        e7.place(x=150,y=100)
        l7=Label(f,bg='red',fg='white',text='P name')
        l7.place(x=100,y=150)
        e8=Entry(f)
        e8.place(x=150,y=150)
        l8=Label(f,bg='red',fg='white',text='P image')
        l8.place(x=100,y=200)
        b6=Button(f,text='upload',command=yaal)
        b6.place(x=150,y=200)
        l9=Label(f,bg='red',fg='white',text='Price') 
        l9.place(x=100,y=250)
        e9=Entry(f)
        e9.place(x=150,y=250)
        l10=Label(f,bg='red',fg='white',text='quantity')
        l10.place(x=100,y=300)
        e10=Entry(f)
        e10.place(x=150,y=300)
        b7=Button(f,text='save',command=lambda:resh(e7,e8,fp,e9,e10))
        b7.place(x=150,y=350)
        st1=Entry(f)
        st1.place(x=300,y=350)
        st2=Entry(f)
        st2.place(x=300,y=400)
        
        b10=Button(f,text='Add stock',command=lambda :mano(st1.get(),st2.get(),f))
        b10.place(x=230,y=350)

    else:
        cur.execute('select * from tab1 where user=? and pass=? ',(e.get(),e1.get()))
        ulogin=cur.fetchone()
        if ulogin!=None:
            userdashboard()
        else:
            messagebox.showinfo('error','user not found')
            
def coco(s,t):
     if s.get()==t.get():
        server.sendmail(send_adress,usermail,msg2)
     else:
        print("password and confirm password are not same")

def leno(m,n,p):
    q=m.get()
    w=n.get()
    z=p.get()
    cur.execute('insert into tab1(mail,user,pass)values(?,?,?)',(q,w,z,))
    con.commit()
    cur.execute('select * from tab1')
    p=cur.fetchall()
    print(p)
    
def acer(d,v):
    if d==v.get():
        messagebox.showinfo("otp","otp success")
    else:
        messagebox.showinfo("error","wrong otp")


def ver(ck):
    cur.execute('select *from tab1 where user=?',(ck,))
    use=cur.fetchone()
    if use:
        messagebox.showinfo("sucess","user already exist")

def ini():
    c=Tk()
    l2=Label(c,bg='red',fg='white',text='mail id')
    l2.place(x=100,y=50)
    e2=Entry(c)
    e2.place(x=200,y=50)
    l3=Label(c,bg='red',fg='white',text='Username')
    l3.place(x=100,y=100)
    e3=Entry(c)
    e3.place(x=200,y=100)
    l4=Label(c,bg='red',fg='white',text='password')
    l4.place(x=100,y=150)
    e4=Entry(c)
    e4.place(x=200,y=150)
    l5=Label(c,bg='red',fg='white',text='confirm password')
    l5.place(x=100,y=200)
    e5=Entry(c)
    e5.place(x=250,y=200)
    b3=Button(c,text='send otp',command=lambda:coco(e4,e5))
    b3.place(x=150,y=250)
    e6=Entry(c)
    e6.place(x=100,y=300)
    b4=Button(c,text='verify otp',command=lambda:acer(d,e6))
    b4.place(x=200,y=300)
    b5=Button(c,text='save',command=lambda:leno(e2,e3,e4))
    b5.place(x=100,y=350)
    bt5=Button(c,text='verify user',command=lambda:ver(e3.get()))
    bt5.place(x=400,y=100)

def sam():
    print("sam")

def show():
    if e1.cget('show')=='*':
        e1.config(show='')
        sb.config(text='hide',bg='purple',fg='white')

    else:
        e1.config(show='*')
        sb.config(text='show')
        

l=Label(a,bg='red',fg='white',text='Username')
l.place(x=100,y=100)
e=Entry(a)
e.place(x=200,y=100)
l1=Label(a,bg='red',fg='white',text='password')
l1.place(x=100,y=150)
e1=Entry(a,show='*')
e1.place(x=200,y=150)
sb=Button(a,text='Show',command=show)
sb.place(x=350,y=150)
b=Button(a,text='login',command=lambda:fun(e,e1))
b.place(x=200,y=200)
b1=Button(a,text='register',command=ini)
b1.place(x=100,y=200)
b2=Button(a,text='Forget password',command=sam)
b2.place(x=150,y=250)
