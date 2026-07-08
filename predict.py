import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

model=tf.keras.models.load_model("model/malaria_model.h5")

def predict(img_path):

    img=image.load_img(img_path,target_size=(128,128))

    img=image.img_to_array(img)

    img=img/255

    img=np.expand_dims(img,axis=0)

    pred=model.predict(img)[0][0]

    if pred>0.5:

        label="Uninfected"

        confidence=pred*100

    else:

        label="Parasitized"

        confidence=(1-pred)*100

    return label,round(confidence,2)