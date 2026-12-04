#include <Wire.h>
#include <Adafruit_BMP085.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>

Adafruit_BMP085 bmp;
Adafruit_MPU6050 mpu;

void setup() {
  Serial.begin(115200);

  if (!bmp.begin()) {
    Serial.println("BMP180 not found!");
    while (1);
  }

  Serial.println("BMP180 ready!");

  while (!mpu.begin()) {
    Serial.println("MPU6050 not connected!");
    delay(1000);
  }
  Serial.println("MPU6050 ready!");
}

void loop() {
  sensors_event_t event;
  mpu.getAccelerometerSensor()->getEvent(&event);

  float temperature = bmp.readTemperature();
  int32_t pressure = bmp.readPressure();
  float altitude = bmp.readAltitude();

  Serial.print("[");
  Serial.print(millis());
  Serial.print("] ");

  Serial.print("Temperature: ");
  Serial.print(temperature);
  Serial.print(" C | ");

  Serial.print("Pressure: ");
  Serial.print(pressure);
  Serial.print(" Pa | ");

  Serial.print("Altitude: ");
  Serial.print(altitude);
  Serial.println(" m");

  float acel_x = event.acceleration.x;
  float acel_y = event.acceleration.y;
  float acel_z = event.acceleration.z;

  Serial.print("Accel X: ");
  Serial.print(acel_x);
  Serial.print(", Y: ");
  Serial.print(acel_y);
  Serial.print(", Z: ");
  Serial.print(acel_z);
  Serial.println(" m/s^2");
  delay(1000);

}