from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from typing import Optional

app = FastAPI()

filmes = [
    {
        "id": 1,
        "titulo": "Titanic",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSQAG31iXM0ttrUA8r3hIjCv01cKGrkaE_ZvQ&s",
        "genero": "Romance",
        "ano": 1997,
    },
    {
        "id": 2,
        "titulo": "Se Beber não case",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR--eN4kv5ZEYGthdSZ7KKxwUb7wHIw85Ad9A&s",
        "genero": "Comedia",
        "ano": 2009,
    },
    {
        "id": 3,
        "titulo": "Emilia Perez",
        "img": "https://ingresso-a.akamaihd.net/prd/img/movie/emilia-perez/13b5705e-4d73-4d76-93aa-c080678465c4.webp",
        "genero": "Musical",
        "ano": 2025,
    },
    {
        "id": 4,
        "titulo": "A Empregada",
        "img": "https://ingresso-a.akamaihd.net/prd/img/movie/a-empregada/4e37e5ca-5b88-4eee-8bee-07842a605e2f.webp",
        "genero": "Suspense",
        "ano": 2026,
    },
    {
        "id": 5,
        "titulo": "A Festa das Salsichas",
        "img": "https://br.web.img2.acsta.net/pictures/16/09/20/19/46/556589.jpg",
        "genero": "Comedia",
        "ano": 2016 ,
    },
    {
        "id": 6,
        "titulo": "Emoji, o Filme",
        "img": "https://play-lh.googleusercontent.com/dCrOp7c8d4_2vDvusaBCOy1bnF6GE0xpvz7k1rfwjNZvPoctfzMiifvQQcmao_EXk9w",
        "genero": "Romance",
        "ano": 2017,
    },
    {
        "id": 7,
        "titulo": "Joe e as Baratas",
        "img": "https://image.tmdb.org/t/p/original//2PiDjrkhFP7tnnX1iATEgpDqySO.jpg",
        "genero": "Comedia",
        "ano": 1996,
    },
    {
        "id": 8,
        "titulo": "A Branca de Neve(2025)",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSb501w048zRm4Nl5jjGVYGaLS8Bu6pPdSEwQ&s",
        "genero": "Infantil",
        "ano": 2025,
    },
    {
        "id": 9,
        "titulo": "Silvio Santos Vem Aí",
        "img": "https://ingresso-a.akamaihd.net/prd/img/movie/silvio-santos-vem-ai/a59e6899-9a5f-4b04-8cd9-5e4ecb66bdca.webp",
        "genero": "Drama",
        "ano": 2025,
    },
    {
        "id": 10,
        "titulo": "Five Nights at Freddy's - O Pesadelo Sem Fim",
        "img": "https://br.web.img2.acsta.net/pictures/23/06/27/21/17/2320488.jpg",
        "genero": "Terror",
        "ano": 2023,
    },
    {
        "id": 11,
        "titulo": "Urso do pó branco",
        "img": "https://m.media-amazon.com/images/M/MV5BZDUzMjIyODAtYTAyMi00YzJmLWJjMTQtODM4NzhjYjkyYTkwXkEyXkFqcGc@._V1_.jpg",
        "genero": "Terror",
        "ano": 2023,
    },
    {
        "id": 12,
        "titulo": "Ursinho Pooh: Sangue e Mel",
        "img": "https://br.web.img3.acsta.net/pictures/23/06/23/23/46/3407854.jpg",
        "genero": "Terror",
        "ano": 2022,
    },
    {
        "id": 13,
        "titulo": "Mouse Trap - A Diversão Agora é Outra",
        "img": "https://ingresso-a.akamaihd.net/prd/img/movie/mouse-trap-a-diversao-agora-e-outra/a87c673c-c554-46a5-b3bf-43e91c2e673d.webp",
        "genero": "Terror",
        "ano": 2024,
    },
    {
        "id": 14,
        "titulo": "Bambi: O Reckoning",
        "img": "https://i0.wp.com/geekpopnews.com.br/wp-content/uploads/2025/05/Bambi-The-Reckoning-poster.webp?resize=840%2C1200&ssl=1",
        "genero": "Terror",
        "ano": 2025,
    },

]

@app.get("/", response_class=HTMLResponse)
def home():
    return """
<html>

<head>

<title>MobileFlix</title>

<style>

body{
font-family:Arial;
background:#111;
color:white;
margin:40px;
}

.header{
display:flex;
justify-content:space-between;
gap:40px;
flex-wrap:wrap;
}

input, select{
padding:8px;
margin:5px;
border-radius:5px;
border:none;
}

button{
padding:8px 12px;
background:#e50914;
color:white;
border:none;
border-radius:5px;
cursor:pointer;
}

.grid{
display:flex;
flex-wrap:wrap;
gap:20px;
margin-top:30px;
}

.card{
background:#1c1c1c;
border-radius:8px;
width:200px;
overflow:hidden;
box-shadow:0 0 10px rgba(0,0,0,0.5);
}

.card img{
width:100%;
height:300px;
object-fit:cover;
}

.card h3{
margin:10px;
}

.card p{
margin:10px;
font-size:14px;
color:#ccc;
}

.msg{
width:100%;
text-align:center;
margin-top:40px;
color:#aaa;
}

</style>

</head>

<body>

<h1>MobileFlix</h1>

<div class="header">

<div>

<h2>Buscar</h2>

<input type="text" id="filtroTitulo" placeholder="Título" oninput="buscarFilmes()">

<select id="filtroGenero" onchange="buscarFilmes()">
<option value="">Todos os gêneros</option>
</select>

</div>

<div>

<h2>Adicionar Filme</h2>

<form onsubmit="adicionarFilme(event)">

<input type="text" id="titulo" placeholder="Título" required>

<select id="genero"></select>

<input type="number" id="ano" placeholder="Ano" required>

<input type="text" id="img" placeholder="URL da imagem" required>

<button type="submit">Adicionar</button>

</form>

</div>

</div>

<div class="grid" id="filmes"></div>

<script>

async function carregarGeneros(){

let resposta = await fetch("/filmes")
let dados = await resposta.json()

let generos = new Set()

dados.forEach(f => generos.add(f.genero))

let selectBusca = document.getElementById("filtroGenero")
let selectAdd = document.getElementById("genero")

selectBusca.innerHTML = '<option value="">Todos os gêneros</option>'
selectAdd.innerHTML = ""

generos.forEach(g => {

selectBusca.innerHTML += `<option value="${g}">${g}</option>`
selectAdd.innerHTML += `<option value="${g}">${g}</option>`

})

}


async function buscarFilmes(){

let titulo = document.getElementById("filtroTitulo").value
let genero = document.getElementById("filtroGenero").value

let url = `/filmes?titulo=${titulo}&genero=${genero}`

let resposta = await fetch(url)
let dados = await resposta.json()

let area = document.getElementById("filmes")

area.innerHTML = ""

if(dados.length === 0){

area.innerHTML = `
<div class="msg">
<h2>Nenhum filme encontrado</h2>
<p>Tente buscar por outro título ou gênero.</p>
</div>
`

return
}

dados.forEach(f => {

area.innerHTML += `
<div class="card">

<img src="${f.img}">

<h3>${f.titulo}</h3>

<p>Gênero: ${f.genero}</p>

<p>Ano: ${f.ano}</p>

</div>
`

})

}


async function adicionarFilme(event){

event.preventDefault()

let titulo = document.getElementById("titulo").value
let genero = document.getElementById("genero").value
let ano = document.getElementById("ano").value
let img = document.getElementById("img").value

let formData = new FormData()

formData.append("titulo", titulo)
formData.append("genero", genero)
formData.append("ano", ano)
formData.append("img", img)

await fetch("/filmes",{
method:"POST",
body:formData
})

carregarGeneros()
buscarFilmes()

}

carregarGeneros()
buscarFilmes()

</script>

</body>

</html>
"""


@app.get("/filmes")
def buscar_filmes(
    titulo: Optional[str] = None,
    genero: Optional[str] = None
):

    resultado = filmes

    if titulo:
        resultado = [f for f in resultado if titulo.lower() in f["titulo"].lower()]

    if genero:
        resultado = [f for f in resultado if genero.lower() in f["genero"].lower()]

    return resultado


@app.get("/filmes/{filme_id}")
def filme_por_id(filme_id: int):

    for f in filmes:
        if f["id"] == filme_id:
            return f

    return {"erro": "Filme não encontrado"}


@app.post("/filmes")
def adicionar_filme(
    titulo: str = Form(...),
    genero: str = Form(...),
    ano: int = Form(...),
    img: str = Form(...)
):

    novo = {
        "id": len(filmes) + 1,
        "titulo": titulo,
        "genero": genero,
        "ano": ano,
        "img": img
    }

    filmes.append(novo)

    return novo