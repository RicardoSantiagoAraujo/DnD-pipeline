// import { marked } from "https://cdn.jsdelivr.net/npm/marked/lib/marked.esm.js";
import { marked } from "../node_modules/marked/lib/marked.esm.js";

const json = "../output/monsters.json";

function fetchAndApplyData(): any {
  fetch(json)
    .then((response) => response.json())
    .then((data) => {
      // showJson(data);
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
    monster_element.classList.add("monster-list__item");
    // Fields to be excluded from AUTOMATIC addition
    let exclude_from_list = ["name", "img_main"];
    var field_rows = "";
    for (var field in monster) {
      let value = monster[field];
      console.log(value);
      if (typeof value === "string") {
        // Convert any markdown to html
        value = marked(value);
        // exclude paragraph tags
        value = value.replace(/<\/?p>/g, "");
      }
      if (!exclude_from_list.includes(field) && value != null && value != "") {
        if (Array.isArray(value)) {
          var subfield_list = "";
          for (var subfield in value) {
            console.log(value[subfield]);
            const keyValueString = Object.entries(value[subfield])
              .map(([key, value]) => `<span class=li__key>${key}</span>: <span class=li__val>${value}</span>`)
              .join(", ");

            subfield_list += `<li>${keyValueString}`;
          }
          value = `<ul class="subfield-list">${subfield_list}</ul>`;
        }
        field_rows += `<tr><td class="td__key">${field}</td> <td class="td__val">${value}</td></tr>`;
      }
    }

    let image = monster.img_main
      ? monster.img_main
      : "./assets/images/dnd_logo2_inverted.png";

    monster_element.innerHTML = `
        <div class="monster_container">
          <a href="https://example.com" target="_blank">
            <h1>${monster.name}</h1>
            <div class="monster__content">
              <table class="monster__content__autofilled">
                <tbody>
                  ${field_rows}
                </tbody>
              </table>
              <img src=${image} alt="monster Image" style="width: 150px;" />
            </div>
          </a>
        </div>
        `;
    list.appendChild(monster_element);
  });
}
