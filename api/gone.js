/* Marque en Gros : adresses de l'ancien WordPress supprimées volontairement (/feed, /wp-json, /wp-admin…).
   Répond 410 « Gone » : Google les retire de son index plus vite qu'avec une 404. */
module.exports = (req, res) => {
  res.statusCode = 410;
  res.setHeader('Content-Type', 'text/plain; charset=utf-8');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.setHeader('Cache-Control', 'public, max-age=86400');
  res.end('410 Gone : cette page a été supprimée. https://marqueengros.com/');
};
