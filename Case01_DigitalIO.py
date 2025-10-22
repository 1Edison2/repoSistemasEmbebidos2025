import RPi.GPIO as GPIO #Llamar a la libreria que permite utilizar los pines GPIO y renombralo de una manera más simple.
import time #Llamar a la libreria que permite trabajar con funciones de manejo de tiempo.

PIN_BOTON =   3
PIN_LED = 7

estadoBoton = 0 #Inicializar una variable para almacenar el estado del botón

GPIO.setmode(GPIO.BOARD) #Configurar los pines de  Raspberry según la numeración física.
GPIO.setup(PIN_LED, GPIO.OUT) #Configurar el PIN físico 7 como salida.
GPIO.setup(PIN_BOTON, GPIO.IN) #Configurar el PIN FISICO 3 como entrada.


while True:  #Ciclo infinito (Void loop)
	estadoBoton = GPIO.input(PIN_BOTON) #Leer entrada digital
	GPIO.output(7, estadoBoton) #Enviar el estado del botón al PIN 7 (digitalWrite).
	
	if estadoBoton == 1: #Si el botón está presionado, entonces:
		print("ENCENDIDO") #Imprima mensaje de encendido.
		time.sleep(1) #Realizar una pausa de 1 seg.
	else: #Si el botón no está presionado, entonces:
		print("APAGADO") #Imprima el mensaje de APAGADO.
		time.sleep(1)
