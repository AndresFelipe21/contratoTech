/** Ayudantes de construccion de DOM sin `innerHTML`. */

const PROPERTY_KEYS = new Set([
  "value",
  "checked",
  "disabled",
  "hidden",
  "selected",
  "required",
  "readOnly",
  "multiple",
  "type",
  "name",
  "id",
  "placeholder",
  "href",
  "target",
  "rel",
  "min",
  "max",
  "step",
  "rows",
  "cols",
  "autocomplete",
  "maxLength",
  "minLength",
]);

function appendChild(node, child) {
  if (child === null || child === undefined || child === false) {
    return;
  }
  if (Array.isArray(child)) {
    child.forEach((item) => appendChild(node, item));
    return;
  }
  if (child instanceof Node) {
    node.appendChild(child);
    return;
  }
  node.appendChild(document.createTextNode(String(child)));
}

/**
 * Crea un elemento.
 * @param {string} tag
 * @param {Object} options propiedades, atributos (`attrs`), dataset y eventos (`onClick`).
 * @param {...*} children nodos o texto.
 */
export function el(tag, options = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(options || {})) {
    if (value === null || value === undefined || value === false) {
      continue;
    }
    if (key === "class") {
      node.className = value;
    } else if (key === "text") {
      node.textContent = value;
    } else if (key === "dataset") {
      Object.assign(node.dataset, value);
    } else if (key === "attrs") {
      for (const [name, attrValue] of Object.entries(value)) {
        if (attrValue === null || attrValue === undefined || attrValue === false) {
          continue;
        }
        node.setAttribute(name, attrValue === true ? "" : String(attrValue));
      }
    } else if (key.startsWith("on") && typeof value === "function") {
      node.addEventListener(key.slice(2).toLowerCase(), value);
    } else if (key === "style") {
      throw new Error("No se permite estilo en linea (CSP).");
    } else if (PROPERTY_KEYS.has(key)) {
      node[key] = value;
    } else {
      node.setAttribute(key, value === true ? "" : String(value));
    }
  }
  children.forEach((child) => appendChild(node, child));
  return node;
}

export function fragment(...children) {
  const node = document.createDocumentFragment();
  children.forEach((child) => appendChild(node, child));
  return node;
}

export function clear(node) {
  while (node.firstChild) {
    node.removeChild(node.firstChild);
  }
}

export function replace(node, ...children) {
  clear(node);
  children.forEach((child) => appendChild(node, child));
  return node;
}

export function byId(id) {
  return document.getElementById(id);
}

const SVG_NS = "http://www.w3.org/2000/svg";

/**
 * Crea un SVG inline de forma segura sin `innerHTML`.
 * @param {string} viewBox
 * @param {Array<{tag: string, attrs: Object}>} shapes
 * @param {Object} options
 */
export function svg(viewBox, shapes = [], options = {}) {
  const node = document.createElementNS(SVG_NS, "svg");
  node.setAttribute("viewBox", viewBox);
  node.setAttribute("fill", options.fill || "none");
  node.setAttribute("aria-hidden", options.ariaHidden !== false ? "true" : "false");
  if (options.class) {
    node.setAttribute("class", options.class);
  }
  if (options.width) {
    node.setAttribute("width", String(options.width));
  }
  if (options.height) {
    node.setAttribute("height", String(options.height));
  }
  if (options.stroke) {
    node.setAttribute("stroke", options.stroke);
  }
  if (options.strokeWidth) {
    node.setAttribute("stroke-width", String(options.strokeWidth));
  }
  if (options.strokeLinecap) {
    node.setAttribute("stroke-linecap", options.strokeLinecap);
  }
  if (options.strokeLinejoin) {
    node.setAttribute("stroke-linejoin", options.strokeLinejoin);
  }
  for (const shape of shapes) {
    const child = document.createElementNS(SVG_NS, shape.tag);
    for (const [k, v] of Object.entries(shape.attrs || {})) {
      child.setAttribute(k, String(v));
    }
    node.appendChild(child);
  }
  return node;
}
