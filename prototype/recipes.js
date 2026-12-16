// BarWatch starter menu. Standard, widely used specs; venues override these in the manager console.
// Step types: pour {bottle, oz} is timed by the watch; action {icon, text, secs?} is tap-to-advance.
// "bottle" keys map to INVENTORY below.
window.INVENTORY = {
  vodka:      { name: "Tito's Vodka",        ml: 1000, cost: 24 },
  rum:        { name: "White Rum",           ml: 1000, cost: 18 },
  tequila:    { name: "Blanco Tequila",      ml: 1000, cost: 26 },
  bourbon:    { name: "Bourbon",             ml: 1000, cost: 28 },
  rye:        { name: "Rye Whiskey",         ml: 1000, cost: 30 },
  gin:        { name: "London Dry Gin",      ml: 1000, cost: 25 },
  campari:    { name: "Campari",             ml: 750,  cost: 27 },
  sweetverm:  { name: "Sweet Vermouth",      ml: 750,  cost: 14 },
  triple:     { name: "Orange Liqueur",      ml: 750,  cost: 22 },
  coffeeliq:  { name: "Coffee Liqueur",      ml: 750,  cost: 21 },
  lime:       { name: "Lime Juice",          ml: 1000, cost: 6 },
  lemon:      { name: "Lemon Juice",         ml: 1000, cost: 6 },
  simple:     { name: "Simple Syrup",        ml: 1000, cost: 3 },
  cranberry:  { name: "Cranberry Juice",     ml: 1000, cost: 4 },
  raspberry:  { name: "Raspberry Syrup",     ml: 750,  cost: 9 },
};

const P = (bottle, oz) => ({ type: "pour", bottle, oz });
const S = (icon, text, secs) => ({ type: "action", icon, text, secs });

window.RECIPES = [
  { id: "mojito", name: "Mojito", glass: "Collins", steps: [
    S("🍋‍🟩", "Muddle ½ lime + 8 mint leaves in the glass"),
    P("simple", 0.75), P("rum", 2),
    S("🧊", "Fill with crushed ice"), S("🫧", "Top with soda, quick stir"), S("🌿", "Garnish: mint sprig") ] },
  { id: "margarita", name: "Margarita", glass: "Rocks, salt rim", steps: [
    S("🧂", "Salt half the rim"), P("tequila", 2), P("triple", 1), P("lime", 1),
    S("🧊", "Fill shaker with ice"), S("🍸", "Shake hard", 10), S("🥃", "Strain over fresh ice"), S("🍋‍🟩", "Garnish: lime wheel") ] },
  { id: "old-fashioned", name: "Old Fashioned", glass: "Rocks", steps: [
    S("🧊", "Sugar cube + 2 dashes bitters, splash of water, muddle"), P("bourbon", 2),
    S("🧊", "Add one large cube"), S("🥄", "Stir", 20), S("🍊", "Express orange peel, drop in") ] },
  { id: "negroni", name: "Negroni", glass: "Rocks", steps: [
    P("gin", 1), P("campari", 1), P("sweetverm", 1),
    S("🧊", "Add ice to mixing glass"), S("🥄", "Stir", 20), S("🥃", "Strain over a large cube"), S("🍊", "Garnish: orange peel") ] },
  { id: "daiquiri", name: "Daiquiri", glass: "Coupe", steps: [
    P("rum", 2), P("lime", 1), P("simple", 0.75),
    S("🧊", "Fill shaker with ice"), S("🍸", "Shake hard", 10), S("🍸", "Double strain into chilled coupe") ] },
  { id: "whiskey-sour", name: "Whiskey Sour", glass: "Rocks", steps: [
    P("bourbon", 2), P("lemon", 0.75), P("simple", 0.75),
    S("🧊", "Fill shaker with ice"), S("🍸", "Shake hard", 12), S("🥃", "Strain over fresh ice"), S("🍒", "Garnish: cherry + orange") ] },
  { id: "moscow-mule", name: "Moscow Mule", glass: "Copper mug", steps: [
    S("🧊", "Fill mug with ice"), P("vodka", 2), P("lime", 0.5),
    S("🫧", "Top with ginger beer"), S("🍋‍🟩", "Garnish: lime wedge") ] },
  { id: "cosmo", name: "Cosmopolitan", glass: "Martini", steps: [
    P("vodka", 1.5), P("triple", 0.75), P("lime", 0.5), P("cranberry", 1),
    S("🧊", "Fill shaker with ice"), S("🍸", "Shake hard", 10), S("🍸", "Strain into chilled glass"), S("🍊", "Garnish: orange twist") ] },
  { id: "espresso-martini", name: "Espresso Martini", glass: "Coupe", steps: [
    P("vodka", 1.5), P("coffeeliq", 1), S("☕", "Add 1 oz fresh espresso"), P("simple", 0.25),
    S("🧊", "Fill shaker with ice"), S("🍸", "Shake very hard", 15), S("🍸", "Double strain"), S("🫘", "Garnish: 3 coffee beans") ] },
  { id: "manhattan", name: "Manhattan", glass: "Coupe", steps: [
    P("rye", 2), P("sweetverm", 1), S("💧", "2 dashes Angostura bitters"),
    S("🧊", "Add ice to mixing glass"), S("🥄", "Stir", 20), S("🍸", "Strain into chilled coupe"), S("🍒", "Garnish: cherry") ] },
  { id: "vodka-soda", name: "Vodka Soda", glass: "Highball", steps: [
    S("🧊", "Fill glass with ice"), P("vodka", 1.5), S("🫧", "Top with soda"), S("🍋‍🟩", "Garnish: lime wedge") ] },
  { id: "mad-dog", name: "Mad Dog Shot", glass: "Shot", house: true, steps: [
    P("raspberry", 0.25), P("vodka", 1), S("🌶️", "Float 3 drops hot sauce — no stir") ] },
];
