from tkinter import*
tk = Tk()


canvas = Canvas(tk,width = 500,height = 500)
canvas.pack()

def change_magicly():
    canvas.create_rectangle(0,0,500,500,fill = 'blue',outline = 'blue')

    canvas.create_arc(225,30,300,110,extent = 359,style = 'chord',fill = 'white',outline = 'white')

    canvas.create_oval(70,100,130,160,fill = 'gray',outline ='')
    canvas.create_oval(100,80,180,160,fill = 'gray',outline ='')
    canvas.create_oval(150,100,210,160,fill = 'gray',outline ='')
    canvas.create_oval(110,120,190,170,fill = 'gray',outline ='')

    canvas.create_polygon(110,200,150,170,130,170,fill = 'yellow',outline = 'orange')
    canvas.create_polygon(80,200,100,160,90,160,fill = 'yellow',outline = 'orange')

    canvas.create_polygon(60,40,63,48,72,48,65,54,68,64,60,58,52,64,55,54,48,48,57,48,fill='white',outline='lightyellow')
    canvas.create_polygon(300,50,303,58,312,58,305,64,308,74,300,68,292,74,295,64,288,58,297,58,fill='white',outline='lightyellow')
    canvas.create_polygon(220,20,223,28,232,28,225,34,228,44,220,38,212,44,215,34,208,28,217,28,fill='white',outline='lightyellow')
    canvas.create_polygon(340,100,343,108,352,108,345,114,348,124,340,118,332,124,335,114,328,108,337,108,fill='white',outline='lightyellow')

    #چمن
    canvas.create_arc(0,400,200,575,extent = 359,style ='chord',fill = 'green',outline = 'green' )
    canvas.create_arc(150,380,400,575,extent = 359,style ='chord',fill = 'green',outline = 'green' )
    canvas.create_arc(350,400,550,575,extent = 359,style ='chord',fill = 'green',outline = 'green' )
    #خانه
    canvas.create_rectangle(240,380,300,330,fill = 'orange',outline = 'orange')
    #سقف خونه   
    canvas.create_line(240,330,270,300,fill = 'red')
    canvas.create_line(300,330,269,300,fill = 'red')
    #در خونه
    canvas.create_rectangle(260,360,280,380,fill = 'gray',outline = 'gray')
    #پنجره خونه
    canvas.create_rectangle(245,335,260,350,fill = 'white',outline = 'black')
    #تنه درخت
    canvas.create_rectangle(440,405,460,340,fill = 'brown',outline = 'brown')
    #برگاي درخت
    canvas.create_arc(435,360,465,280,extent = 359,style = 'chord',fill = 'green',outline = 'green')


    canvas.create_text(450,30,text = 'Night',fill = 'yellow',font = ('BNnazanin',20))

btn  = Button(tk,text = "click for Magic",command = change_magicly)
btn.pack()



#چمن
canvas.create_arc(0,400,200,575,extent = 359,style ='chord',fill = 'green',outline = 'green' )
canvas.create_arc(150,380,400,575,extent = 359,style ='chord',fill = 'green',outline = 'green' )
canvas.create_arc(350,400,550,575,extent = 359,style ='chord',fill = 'green',outline = 'green' )
#خانه
canvas.create_rectangle(240,380,300,330,fill = 'orange',outline = 'orange')
#سقف خونه
canvas.create_line(240,330,270,300,fill = 'red')
canvas.create_line(300,330,269,300,fill = 'red')
#در خونه
canvas.create_rectangle(260,360,280,380,fill = 'gray',outline = 'gray')
#پنجره خونه
canvas.create_rectangle(245,335,260,350,fill = 'white',outline = 'black')
#شکل خورشيد
canvas.create_arc(225,30,300,110,extent = 359,style = 'chord',fill = 'yellow',outline = 'yellow')
#خط هاي خورشيد
canvas.create_line(260,25,260,10,fill = 'yellow')
canvas.create_line(260,120,260,135,fill = 'yellow')
canvas.create_line(215,70,200,70,fill = 'yellow')
canvas.create_line(310,70,325,70,fill = 'yellow')
canvas.create_line(230,37,205,15,fill = 'yellow')
canvas.create_line(230,98,205,120,fill = 'yellow')
canvas.create_line(290,37,315,15,fill = 'yellow')
canvas.create_line(290,100,315,120,fill = 'yellow')
#شکل ابر
canvas.create_oval(70,100,130,160,fill = 'blue',outline ='')
canvas.create_oval(100,80,180,160,fill = 'blue',outline ='')
canvas.create_oval(150,100,210,160,fill = 'blue',outline ='')
canvas.create_oval(110,120,190,170,fill = 'blue',outline ='')

#پرنده يک
canvas.create_line(200,210,180,180)
canvas.create_line(200,210,220,180)
#پرنده دو
canvas.create_line(150,250,130,230)
canvas.create_line(150,250,170,230)
#پرنده سه
canvas.create_line(100,220,80,190)
canvas.create_line(100,220,120,190)

#تنه درخت
canvas.create_rectangle(440,405,460,340,fill = 'brown',outline = 'brown')
#برگاي درخت
canvas.create_arc(435,360,465,280,extent = 359,style = 'chord',fill = 'green',outline = 'green')

canvas.create_text(450,30,text = 'Day',fill = 'black',font = ('BNnazanin',20))





















