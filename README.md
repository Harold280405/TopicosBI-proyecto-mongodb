# TopicosBI-proyecto-mongodb

## Descripción

Proyecto educativo desarrollado para el aprendizaje de MongoDB y
MongoDB Atlas mediante Python y Visual Studio Code, utilizando una
base de datos orientada a la gestión de libros y editores de una biblioteca.

## Tecnologías utilizadas

- Python
- MongoDB Community Server
- MongoDB Atlas
- MongoDB Compass
- PyMongo
- Python-dotenv
- Pandas
- Matplotlib
- Jupyter Notebook
- Visual Studio Code
- Git y GitHub
- Jenkins

## Estructura del proyecto

```text
TopicosBI-proyecto-mongodb/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── data/
│   └── sample_data.json
├── notebook/
│   ├── connect.py
│   ├── inserts.py
│   ├── inserts.ipynb
│   ├── reads.py
│   ├── updates.py
│   ├── deletes.py
│   ├── advanced_queries.py
│   ├── aggregation_examples.py
│   ├── indexes_and_perf.py
│   └── tutorial_mongodb.ipynb
└── Jenkinsfile
```

## Configuración del entorno

### 1. Crear el entorno virtual

```bash
python -m venv myenv
```

### 2. Activar el entorno virtual

```bash
source myenv/Scripts/activate
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

## Configuración de las variables de entorno

Crear un archivo `.env` tomando como referencia el archivo `.env.example`.

```dotenv
MONGODB_URI=mongodb://localhost:27017
MONGODB_URI_ATLAS=mongodb+srv://<usuario>:<password>@<cluster>.mongodb.net/
MONGODB_NAME=biblioteca27
```

El archivo `.env` contiene las credenciales privadas de conexión,
por lo que no debe incluirse en el repositorio de GitHub.

## Base de datos

El proyecto utiliza la base de datos `biblioteca27`, compuesta por
las siguientes colecciones:

- **libros:** almacena información sobre los libros, autores, años
  de publicación, categorías y disponibilidad.
- **editores:** almacena información sobre las editoriales y sus
  respectivos países.

## Ejecución del proyecto

### Verificar la conexión a MongoDB

```bash
python notebook/connect.py
```

### Insertar documentos en una colección vacía

```bash
python notebook/inserts.py
```

### Consultar documentos

```bash
python notebook/reads.py
```

### Actualizar documentos

```bash
python notebook/updates.py
```

### Eliminar documentos

```bash
python notebook/deletes.py
```

### Ejecutar consultas avanzadas

```bash
python notebook/advanced_queries.py
```

### Crear y consultar índices

```bash
python notebook/indexes_and_perf.py
```

### Ejecutar agregaciones

```bash
python notebook/aggregation_examples.py
```

## Notebook interactivo

Abrir el archivo `notebook/tutorial_mongodb.ipynb` en Visual Studio
Code y seleccionar el entorno virtual `myenv` como kernel.

El notebook contiene ejemplos de conexión, inserción de documentos,
consultas, agregaciones, relaciones entre colecciones y visualización
de datos mediante Pandas y Matplotlib.

El archivo `notebook/inserts.ipynb` contiene las operaciones de
inserción de los 23 documentos iniciales.

Ejecutar las celdas de inserción únicamente cuando corresponda,
para evitar documentos duplicados.

## Funcionalidades

- Conexión a MongoDB Localhost y MongoDB Atlas.
- Creación de bases de datos y colecciones.
- Operaciones CRUD.
- Consultas básicas y avanzadas.
- Operadores lógicos y de comparación.
- Consultas en arrays y documentos embebidos.
- Ordenamiento, límites y conteo de documentos.
- Creación y administración de índices.
- Pipelines de agregación.
- Relación entre colecciones mediante `$lookup`.
- Visualización de datos con Pandas y Matplotlib.
- Control de versiones mediante Git y GitHub.
- Integración continua mediante Jenkins.

## Integración continua

El proyecto incluye un archivo `Jenkinsfile` destinado a automatizar
la descarga del repositorio, la instalación de dependencias y la
ejecución de pruebas de validación mediante Jenkins.

## Autor

**Robert Harol Saucedo Salazar**

GitHub: [Harold280405](https://github.com/Harold280405)

Proyecto académico — Tópicos de Business Intelligence.