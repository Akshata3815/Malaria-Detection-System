import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D,MaxPooling2D,Flatten,Dense,Dropout

IMG_SIZE=128

train=ImageDataGenerator(
rescale=1./255,
validation_split=0.2)

train_data=train.flow_from_directory(
"dataset",
target_size=(IMG_SIZE,IMG_SIZE),
batch_size=32,
class_mode='binary',
subset='training')

val_data=train.flow_from_directory(
"dataset",
target_size=(IMG_SIZE,IMG_SIZE),
batch_size=32,
class_mode='binary',
subset='validation')

model=Sequential()

model.add(Conv2D(32,(3,3),activation='relu',input_shape=(128,128,3)))
model.add(MaxPooling2D())

model.add(Conv2D(64,(3,3),activation='relu'))
model.add(MaxPooling2D())

model.add(Conv2D(128,(3,3),activation='relu'))
model.add(MaxPooling2D())

model.add(Flatten())

model.add(Dense(128,activation='relu'))
model.add(Dropout(0.5))

model.add(Dense(1,activation='sigmoid'))

model.compile(
optimizer='adam',
loss='binary_crossentropy',
metrics=['accuracy'])

model.fit(train_data,
validation_data=val_data,
epochs=10)

model.save("model/malaria_model.h5")