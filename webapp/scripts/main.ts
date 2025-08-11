
fetch('../output/monsters.json') 
  .then(response => response.json())
  .then(data => {
    document.getElementById('jsonData')!.textContent = JSON.stringify(data, null, 2);
  })
  .catch(error => {
    console.error('Error loading JSON:', error);
  }); 