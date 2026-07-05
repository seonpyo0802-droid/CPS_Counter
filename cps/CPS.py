import time
import PySimpleGUI as sg
from pathlib import Path
import csv

sg.theme("DarkBrown1")

result=None
testing=False
timer=0
clicks=0
ready='not ready'

clickTester_layout = [
    [sg.Text('CPS TEST',font=("Mono", 100))],
    [sg.Button('CLICK',size=(20,4),key='-CLICKING-'),sg.Button(f'{ready}',key='-READY-',size=(10,4))],
    [sg.HorizontalLine()],
    [sg.Input('Enter Your Name:',key='-INPUT-',size=(20,1))],
    [sg.Text(f'Result: {result} |',font=('Mono',20),key='-RESULT-'),sg.Combo(['1','5','10','15','20'],default_value='5',size=(5,10),key='-SEC-'),sg.Text('seconds',font=('Mono',20))]
]

window = sg.Window('Default', clickTester_layout,element_justification='center')

while True:
    event, values = window.read()
    
    if event == sg.WIN_CLOSED:
        break
    if event == '-CLICKING-':
        if ready=='ready':
            if testing==False:
                secs=values['-SEC-']
                secs=int(secs)
                testing=True
                timer=time.time()
                clicks+=1
            else:
                clicks+=1
                print(clicks)
                if time.time()>=timer+secs:
                    testing=False
                    ready='not ready'
                    window['-READY-'].update(f'{ready}')
                    result=clicks/secs
                    window['-RESULT-'].update(f'{result} clicks per second |')
                    clicks=0
                    
                    file_path=f'GUI/cps/leader board/{secs}secLeaderBoard.csv'
                    with open(file_path,mode='r',newline='') as file:
                        reader=csv.reader(file)
                        current_score=[]
                        for lines in reader:
                            current_score.append(lines[0])
                        if result>float(current_score[0]):
                            current_score=[[result],[values['-INPUT-']]]
                            with open(file_path,mode='w',newline='') as file:
                                writer = csv.writer(file)
                                writer.writerows(current_score)
        else:
            pass
    if event=='-READY-':
        ready='ready'
        window['-READY-'].update(f'{ready}')
window.close()