const json = "../output/monsters.json";

function fetchAndApplyData(): any {
  fetch(json)
    .then((response) => response.json())
    .then((data) => {
      showJson(data);
      createMonsters(data);
    })
    .catch((error) => {
      console.error("Error loading JSON:", error);
    });
}

fetchAndApplyData();

function showJson(data: Array<any>): any {
  document.getElementById("jsonData")!.textContent = JSON.stringify(
    data,
    null,
    2
  );
}

function createMonsters(data: Array<any>): any {
  /**
   * Creates the monster elements in the doc
   */
  let list = document.getElementById("monster-list");
  data.forEach((monster) => {
    let monster_element = document.createElement("li");
    // Fields to be excluded from AUTOMATIC addition
    let exclude_from_list = ["name", "img_main"];
    var field_list = "";
    for (var field in monster) {
      let value = monster[field];
      if (!exclude_from_list.includes(field) && value != null && value != "") {
        if (Array.isArray(value)) {
          // value = "modify list here"
        }

        field_list += `<div><span>${field}</span> : <span>${value}</span></div>`;
      }
    }
    let image = monster.img_main ? monster.img_main : "./assets/images/dnd_logo2.png";

    monster_element.innerHTML = `
        <div class="monster_container">
          <a href="https://example.com" target="_blank">
            ${monster.name}
            <img src=${image} alt="monster Image" style="width: 150px;" />
            ${field_list}
          </a>
        </div>
        `;
    list.appendChild(monster_element);
  });
}
