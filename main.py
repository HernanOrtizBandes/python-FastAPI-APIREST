#Normalmente el archivo principal se suele llamar 'main'

"""API REST: Interfaz de Programación de Aplicaciones -los programas
se pueden comunicar entre si-. Y pueden compartir recursos.
Permite poder hacer un C R U D -Create, Red, Update, Delete- (Crear, Leer, Actualizar y Eliminar)"""



from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid 

# Inicializamos una variable 'app' donde tendrá todas las características de una API REST
app = FastAPI()
        #llamamos a 'FastAPI' para saber que esta app es de este tipo


#Definimos una clase para hacer un modelo. En este caso un modelo de clases de programación
class Curso(BaseModel): #BaseModel se usa en Python para definir la estructura y los tipos de datos esperados para objetos, permitiendo la validación automática, el análisis y la serialización de datos, lo cual es crucial para la integridad de datos en APIs, configuración de aplicaciones y procesamiento de datos externos
    id: Optional[str] = None
    nombre: str
    descripcion: Optional[str] = None #ponemos 'None' ya que al ser opcional puede estar o no
    nivel: str
    duracion: int

# Simularemos una base de datos
cursos_db = [] #es una lista -array-

# CRUD: 
#   1) Read (lectura) GET ALL: Leeremos todos los cursos que haya en la db -base de datos-

#@app.get-->es un momenclatura de 'FastAPI
@app.get("/cursos/", response_model=List[Curso])      #"/cursos/"hacia donde apunta el url    #List[Curso] porque vamos a cargar una lista                                               # con todos los cursos en los 'cursos_db' base de datos
def obtener_cursos():                       
    return cursos_db
                #esta función te devuelve los cursos de la base de datos ´cursos_db'

# CRUD: 
#   2) Create (escribir) POST: agregaremos un nuevo recurso a nuestra db -base de datos-
#@app.post-->es otra momenclatura de 'FastAPI
@app.post("/cursos/", response_model=Curso)#aca no va lista porque vamos agregar UN SOLO CURSO
def crear_curso(curso:Curso):
    curso.id = str(uuid.uuid4()) # Usamos UUID es generador de ID único e irrepetible. Usamos el uuid4 porque es nos da un código random
    cursos_db.append(curso)
    return curso

# CRUD: 
#   3) Read (lectura) GET (individual): Leeremos el curso que coincida con el ID que pidamos
@app.get("/cursos/{curso_id}", response_model=Curso)
def obtener_curso(curso_id:str):
    curso = next((curso for curso in cursos_db if curso.id == curso_id), None) # Con next tomamos la primera coincidencia de la lista -array- de un solo curso (que eso te devuelve)
            #funcion next que nos devuelva un ((curso-->utilizando un for curso in cursos_db....
    
    if curso is None: #si este curso no encuentra en cursos_db ninguno -none- con ese ID te da este mensaje 
        raise HTTPException(status_code=404, detail="Curso no encontrado")
        #raise corta el if              #404= not found -no encontrado-
    return curso 


# CRUD: 
#  4) Update (Actualizar/Modificar) PUT: Modificaremos un recurso que coincida con el ID que mandemos
@app.put("/cursos/{curso_id}", response_model=Curso)
def actualizar_curso(curso_id:str, curso_actualizado:Curso): #curso_id de tipo string y curso_actualizado de tipo Curso
    curso = next((curso for curso in cursos_db if curso.id == curso_id), None) # Con next tomamos la primera coincidencia del array devuelto
    if curso is None:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    curso_actualizado.id = curso_id #si encuentra el ID que siempre tenga el mismo ID y nunca cambie
    index = cursos_db.index(curso) # Buscamos el índice exacto donde está el curso en nuestra lista (DB) y lo guardamos en la variable index
    cursos_db[index] = curso_actualizado #aca lo reempla por el curso_actualizado
    return curso_actualizado


# CRUD: 
#  5) Delete (borrado/baja) DELETE: Eliminaremos un recurso que coincida con el ID que mandemos
@app.delete("/cursos/{curso_id}", response_model=Curso)
def eliminar_curso(curso_id:str):
    curso = next((curso for curso in cursos_db if curso.id == curso_id), None) # Con next tomamos la primera coincidencia del array devuelto
    if curso is None:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    cursos_db.remove(curso)
    return curso