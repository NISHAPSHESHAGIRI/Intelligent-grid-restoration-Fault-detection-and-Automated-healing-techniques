import serial
import time
import sqlite3
import datetime

connection = sqlite3.connect('database.db')
cursor = connection.cursor()

command = """CREATE TABLE IF NOT EXISTS sensors(time TEXT, voltage TEXT, current TEXT, temp TEXT, humidity TEXT, Ac_voltage TEXT)"""
cursor.execute(command)

data = serial.Serial(
                  'COM3',
                  baudrate = 9600,
                  parity=serial.PARITY_NONE,
                  stopbits=serial.STOPBITS_ONE,
                  bytesize=serial.EIGHTBITS,                  
                  timeout=1
                  )
                  
def Read_Data():
    d = data.readline()
    d = d.decode('UTF-8', 'ignore')
    d = d.strip()
    print(d)
    if d:
        d = d.split(',')
        print(d)
        if len(d) == 4:
            print(d)
            from datetime import datetime
            current_time = datetime.now()
            Date = current_time.strftime("%H:%M:%S")
            
            cursor.execute('insert into sensors values(?,?,?,?,?,?)',[Date, d[0], d[1], d[2], d[3], 0] )
            connection.commit()

    time.sleep(0.5)
