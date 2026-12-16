/*
TASK F:

Yagona string argumentga ega findDoublers nomli function tuzing
Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo’lsa
true yokida false natija qaytarsin.

MASALAN: findDoublers(“hello”); natija true qaytadi. Sababi ikki marotaba takrorlangan ‘ll’ harfi mavjud!

*/



// Yechim:

function findDoublers(jumla) {
  let word = jumla.replaceAll(" ", "").toLowerCase().split("").sort()

    for (let i = 0; i < word.length - 1; i ++) {
      if (word[i] === word[i +1]) {
        return true 
      } 
    }

  return false

}
      
       
console.log( findDoublers("He LLO") ) 











/* TASK E: 

Shunday function tuzing, u bitta string argumentni qabul 
qilib o'sha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh"



 
// Yechim:

function getReverse(Jumla){
  const soz =  Jumla.replaceAll(" ", "").toLowerCase().split("").reverse().join("")
  return soz
}


console.log( getReverse( "  H E L L O  " ) );

*/

