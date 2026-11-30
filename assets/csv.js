const BonsaiCsv = {
  parse(text) {
    const records = [];
    let record = [];
    let field = "";
    let quoted = false;
    for (let index = 0; index < text.length; index++) {
      const character = text[index];
      if (quoted) {
        if (character === '"' && text[index + 1] === '"') { field += '"'; index++; }
        else if (character === '"') quoted = false;
        else field += character;
      } else if (character === '"') quoted = true;
      else if (character === ",") { record.push(field); field = ""; }
      else if (character === "\n") { record.push(field); records.push(record); record = []; field = ""; }
      else if (character !== "\r") field += character;
    }
    if (field || record.length) { record.push(field); records.push(record); }
    const [header, ...rows] = records;
    return rows.map((row) => Object.fromEntries(header.map((name, column) => [name, row[column] ?? ""])));
  },

  async load(url) {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`${url}: HTTP ${response.status}`);
    return this.parse(await response.text());
  },
};
