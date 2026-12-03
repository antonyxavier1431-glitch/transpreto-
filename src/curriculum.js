import m01 from "./modules/01.js";
import m02 from "./modules/02.js";
import m03 from "./modules/03.js";
import m04 from "./modules/04.js";
import m05 from "./modules/05.js";
import m06 from "./modules/06.js";
import m07 from "./modules/07.js";
import m08 from "./modules/08.js";
import m09 from "./modules/09.js";
import m10 from "./modules/10.js";
import m11 from "./modules/11.js";
import m12 from "./modules/12.js";
import m13 from "./modules/13.js";
export const modules = [m01,m02,m03,m04,m05,m06,m07,m08,m09,m10,m11,m12,m13];
const references={
 '03':[['SAP — planejamento MRP','https://www.sap.com/brazil/resources/what-is-material-resource-planning-mrp']],
 '08':[['CPC — pronunciamentos contábeis','https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos']],
 '10':[['ISO — sistemas de gestão','https://www.iso.org/management-system-standards.html']],
 '12':[['Microsoft — referências relativas, absolutas e mistas','https://support.microsoft.com/pt-br/excel/switch-between-relative-absolute-and-mixed-references']],
 '13':[['ANPD — titular e agentes de tratamento','https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados']]
};
for(const m of modules)for(const [title,url] of references[m.id]||[])m.sources.push({title,url});
