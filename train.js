
/* TASK E: 

Shunday function tuzing, u bitta string argumentni qabul 
qilib o'sha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh"

*/

 
// Yechim:

function getReverse(Jumla){
  const soz =  Jumla.replaceAll(" ", "").toLowerCase().split("").reverse().join("")
  return soz
}


console.log( getReverse( "  H E L L O  " ) );





