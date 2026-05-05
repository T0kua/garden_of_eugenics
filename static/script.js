async function postData(url = '', data = {}) {
	try{
		const response = await fetch(url, {
			method: "POST",
			headers: { "Content-Type": "application/json" },
			body: JSON.stringify(data) // если нужно что-то отправить
		});
		return response.json(); 
	}catch{
		return "ошибка"; 
	}
}
let draggedItem = null; // глобальная переменная
async function start() {
	const probeDiv = document.getElementById("forma");
	var data = await postData(url="get_inventory")
	var text = ``
	data.forEach(element => {
		text += `<div class="inventory" title="${element.genome}" draggable="true"><p>${element.species}<br>🌱🍠</p></div><br>`
	});


	probeDiv.innerHTML += text
	const inventoryDivs = document.querySelectorAll('.inventory');
	inventoryDivs.forEach(div => {
		div.addEventListener('dragstart', e => {
			draggedItem = div
			e.dataTransfer.setData('text/plain', div.title); // сохраняем данные (например, имя элемента)
			e.dataTransfer.effectAllowed = 'move';
		});
		div.addEventListener('dragend', e => {
            // Если сброс был успешным (drop произошёл), удаляем оригинал
            if (e.dataTransfer.dropEffect === 'move' && draggedItem) {
                draggedItem.remove();
                draggedItem = null;
            }
		});
	});
	const cells = document.querySelectorAll('#ground td');
	cells.forEach(cell => {
		cell.addEventListener('dragover', e => e.preventDefault()); // обязательно
		cell.addEventListener('drop', e => {
			e.preventDefault();
			const clone = draggedItem.cloneNode(true);
			clone.setAttribute("draggable", "false");
			// вставляем в ячейку, например, картинку или текст
			cell.innerHTML = "";
			cell.appendChild(clone);
		});
	});
}

start()