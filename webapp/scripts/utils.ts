// import { marked } from "https://cdn.jsdelivr.net/npm/marked/lib/marked.esm.js";
import { marked } from "../node_modules/marked/lib/marked.esm.js";

// list of fields to be excluded from monster objects on display
var exclude_from_list = new Set<string>();

export function fetchAndApplyData(json: string, howManyMonsters: number): any {
  fetch(json)
    .then((response) => response.json())
    .then((data) => {
      var random_data = getRandomItems(data, howManyMonsters);
      createFilters(random_data);
      updateJsonDisplay(random_data);
      updateMonsterList(random_data, exclude_from_list);
    })
    .catch((error) => {
      console.error("Error loading JSON:", error);
    });
}

function getRandomItems<T>(array: T[], count: number): T[] {
  const shuffled = [...array].sort(() => Math.random() - 0.5);
  return shuffled.slice(0, count);
}

export function updateJsonDisplay(data: Array<any>): void {
  document.getElementById("jsonData")!.textContent = JSON.stringify(
    data,
    null,
    2
  );
}

export function updateMonsterList(
  data: Array<any>,
  exclusion_list: Set<string>
): void {
  /**
   * Creates the monster elements in the doc
   */
  let list = document.getElementById("monster-list");
  // Empty the list first to reset contents
  list.innerHTML = "";

  data.forEach((monster) => {
    let monster_element = document.createElement("li");
    monster_element.classList.add("monster-list__item");
    // Fields to be excluded from AUTOMATIC addition
    let exclude_from_list = ["name", "img_main"];
    var field_rows = "";
    for (var field in monster) {
      let value = monster[field];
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
            const keyValueString = Object.entries(value[subfield])
              .map(
                ([key, value]) =>
                  `<span class=li__key>${key}</span>: <span class=li__val>${value}</span>`
              )
              .join(", ");

            subfield_list += `<li>${keyValueString}`;
          }
          value = `<ul class="subfield-list">${subfield_list}</ul>`;
        }
        var field_key = field.replace(/_/g, " ");
        field_rows += `<tr data-field=${field_key}><td class="td__key">${field_key}</td> <td class="td__val">${value}</td></tr>`;
      }
    }

    console.log(monster);
    let image = monster.img_main && monster.img_main != "http://api.open5e.com/"
      ? monster.img_main
      : monster.type
      ? `./assets/images/monster_types/${monster.type.toLowerCase()}.jpg`
      : `./assets/images/dnd_logo2_inverted.png`;

    monster_element.innerHTML = `
          <div class="monster_container">
            <a href=https://api.open5e.com/monsters/${monster.name ? monster.name.toLowerCase().replaceAll( " ", "-") : ""} target="_blank">
              <h1>${
                !exclusion_list.has("name")
                  ? `${monster.name}`
                  : "<span style='opacity:0'>EMPTY</span>"
              }</h1>
              <div class="monster__content">
                <table class="monster__content__autofilled">
                  <tbody>
                    ${field_rows}
                  </tbody>
                </table>
                ${
                  !exclusion_list.has("img_main")
                    ? `<img src=${image} alt="monster Image"/>`
                    : ""
                }
              </div>
            </a>
          </div>
          `;
    list.appendChild(monster_element);
  });
}

export function createFilters(data: Array<any>): void {
  var filters = document.querySelector<HTMLElement>(".filters__container");
  filters.style.visibility = data.length > 0 ? "visible" : "hidden";
  filters.innerHTML = ""; // reset filters
  for (const [key, value] of Object.entries(data[0])) {
    // Create the checkbox input element
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.id = `checkbox-${key}`;
    checkbox.checked = true; // default state
    const checkmark = document.createElement("span");
    checkmark.classList.add("checkmark");

    // Create a label for the checkbox
    const label = document.createElement("label");
    label.htmlFor = checkbox.id;
    label.textContent = key.replace(/_/g, " ");

    // Append to the DOM (e.g., to the body)
    label.appendChild(checkbox);
    label.appendChild(checkmark);
    filters.appendChild(label);

    // Optional: add event listener
    checkbox.addEventListener("change", () => {
      // console.log(
      //   `Checkbox for "${label.textContent}" is now: ${checkbox.checked ? "checked" : "unchecked"}`
      // );
      if (!checkbox.checked) {
        exclude_from_list.add(key);
      } else {
        exclude_from_list.delete(key);
      }
      console.log(exclude_from_list);
      var filteredData = excludeKeysFromJsonArray(data, exclude_from_list);
      console.log(filteredData);
      updateMonsterList(filteredData, exclude_from_list);
      updateJsonDisplay(filteredData);
    });
  }
}

export function excludeKeysFromJsonArray<T extends Record<string, any>>(
  arr: T[],
  keysToExclude: Set<string>
): Partial<T>[] {
  return arr.map((obj) => {
    const result: Partial<T> = {};
    for (const key in obj) {
      if (!keysToExclude.has(key)) {
        result[key] = obj[key];
      }
    }
    return result;
  });
}
