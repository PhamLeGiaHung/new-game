from guizero import App,PushButton,Text,info
from random import randint
score = 0 
app = App("Forsaken Clickers")
info("How to play?","When you clicked the button you will get point and use it to buy second life")
textscore = Text(app,text= "Azure Score :" + str(score),align= "top",color="black")
def forsakenclick():
    global score
    score += 1
    textscore.value = "Azure Score: " + str(score)
def second():
    global score
    if score < 50:
        info("Error","You not enough Azure score")
    else:
        score -= 50
        clickers.image = "2lives.png"
        textscore.value = "Azure Score: " + str(score)

clickers = PushButton(app,image= "2time.png",command= forsakenclick)
secondlive = PushButton(app,text= "Buy second live"
                                  "Cost 50 Azure coin"
                                  ,command = second)
app.display()