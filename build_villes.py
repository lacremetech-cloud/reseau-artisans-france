"""Génère une page « plombier + ville » pour chacune des villes principales, à partir de la page d'accueil (urgence).
Depuis le 08/12/2026 : 10 pages seulement, chacune avec un vrai contenu propre à la ville.
Les anciennes pages de petites communes sont redirigées (301) vers la ville principale la plus proche :
voir REDIRECTIONS, recopiées dans vercel.json par build_problemes.py.
Lancer : python3 build_problemes.py (qui relance ce fichier)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import seo
BASE = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
TEL = "+33623832029"

# Chaque ville : intro, blocs de texte propres à la ville, communes couvertes (avec une phrase chacune),
# quartiers, FAQ locale, et les anciennes pages redirigées vers elle.
VILLES = [
 dict(slug="plombier-annonay", ville="Annonay", cp="07100", dep="Ardèche",
      intro="Réseau Artisans France est implanté à Annonay. C'est notre ville : nos plombiers y passent tous les jours, du centre ancien jusqu'aux hameaux des hauteurs.",
      blocs=[
        ("Un centre ancien, des rues en pente", "Annonay s'est construite au creux des vallées de la Cance et de la Deûme, avec des maisons de ville et des immeubles anciens serrés le long de rues en pente. Dans ces bâtiments, les installations ont souvent été modifiées par étapes au fil des décennies : raccords anciens, évacuations en fonte, tuyauteries en acier ou parfois encore en plomb. Ce sont des fuites sur raccords, des descentes d'eaux usées qui se bouchent et des colonnes fatiguées qui nous font le plus souvent venir dans le centre."),
        ("Des hivers plus frais qu'en vallée du Rhône", "Annonay est plus en altitude que Valence ou Tournon et les hivers y sont plus froids. Les canalisations qui passent dans un garage, une cave ou un mur exposé souffrent davantage du gel : un tuyau qui éclate en janvier, c'est une intervention classique ici. Même chose pour les chaudières gaz, qui tournent plus longtemps dans l'année et tombent en panne plus souvent en plein hiver. On dépanne la chaudière et, si elle est trop ancienne, on vous fait un devis de remplacement clair."),
        ("Maisons des quartiers et des hauteurs", "Dans les quartiers plus récents et les communes autour, de Davézieux à Boulieu-lès-Annonay, ce sont surtout des maisons individuelles : chauffe-eau électrique qui ne chauffe plus, groupe de sécurité qui goutte, WC qui fuit en continu, recherche de fuite quand le compteur tourne sans raison. On vous dit franchement s'il vaut mieux réparer ou remplacer."),
        ("Les commerces et les professionnels", "On intervient aussi pour les commerces du centre et les entreprises des zones d'activités autour d'Annonay et de Davézieux : sanitaires, évacuations, chauffe-eau, avec une facture détaillée et un rapport d'intervention quand il en faut un."),
      ],
      communes=[
        ("Davézieux", "la commune collée à Annonay, avec ses lotissements et sa zone commerciale : c'est là qu'on arrive le plus vite."),
        ("Boulieu-lès-Annonay, Roiffieux, Saint-Marcel-lès-Annonay", "les communes de la première couronne, surtout des maisons individuelles."),
        ("Vernosc-lès-Annonay, Quintenas, Talencieux, Peaugres", "les villages vers la vallée du Rhône."),
        ("Roussillon, Le Péage-de-Roussillon, Salaise-sur-Sanne", "de l'autre côté du Rhône, côté Isère, à une vingtaine de minutes."),
        ("Satillieu, Saint-Romain-d'Ay, Saint-Alban-d'Ay", "les villages de la vallée de l'Ay, vers l'ouest : l'heure d'arrivée réaliste vous est donnée au téléphone."),
      ],
      quartiers=["Centre-ville", "Le Zodiaque", "Fontanes", "Bernaudin", "Les Perrières", "Vissenty"],
      faq=[("Êtes-vous vraiment une entreprise d'Annonay ?", "Oui, Réseau Artisans France est implantée à Annonay, en Ardèche. C'est d'ici que partent nos plombiers."),
           ("Intervenez-vous dans tout le bassin d'Annonay ?", "Oui : Davézieux, Boulieu-lès-Annonay, Roiffieux, Saint-Marcel-lès-Annonay, Vernosc-lès-Annonay, Quintenas, Talencieux, Peaugres, et côté Isère Roussillon et Le Péage-de-Roussillon."),
           ("Un tuyau a gelé et éclaté, que faire ?", "Coupez l'arrivée d'eau au compteur, coupez l'électricité si l'eau coule près d'une prise, ne chauffez pas le tuyau à la flamme et appelez-nous : on remplace le tronçon abîmé."),
           ("Ma chaudière gaz tombe en panne chaque hiver, faut-il la changer ?", "Pas forcément. On fait d'abord le diagnostic. Si les pannes se répètent sur une chaudière ancienne, on vous montre ce que coûterait la réparation et ce que coûterait le remplacement, et vous choisissez.")],
      anciennes=["plombier-davezieux", "plombier-roussillon"]),

 dict(slug="plombier-valence", ville="Valence", cp="26000", dep="Drôme",
      intro="Valence est au cœur de notre secteur : nos plombiers y interviennent chaque semaine, du centre-ville aux quartiers résidentiels et dans toutes les communes de l'agglomération.",
      blocs=[
        ("Le centre-ville et ses immeubles anciens", "Autour du centre historique, de la Grande Rue aux boulevards, beaucoup d'immeubles ont plusieurs dizaines d'années. Les colonnes d'eau et les descentes d'eaux usées sont communes à tout l'immeuble : une fuite peut vite toucher l'appartement du dessous. On coupe, on trouve l'origine, on vous dit si ça vient de chez vous ou des parties communes, et on vous remet un rapport pour le syndic et l'assurance."),
        ("Les grands quartiers d'habitat", "À Fontbarlettes, au Plan ou au Polygone, on intervient surtout en appartement : WC bouchés, éviers qui ne s'écoulent plus, fuites sous évier, chasses d'eau qui coulent en continu. Pour les bailleurs et les agences, on envoie la facture détaillée et le compte rendu de l'intervention."),
        ("Maisons et quartiers pavillonnaires", "À Valensolles, aux Baumes, à Laprat ou à Châteauvert, ce sont plutôt des maisons : chauffe-eau électriques en fin de vie, recherches de fuite quand la facture d'eau grimpe, regards extérieurs et évacuations qui se bouchent. L'eau de la vallée du Rhône est plutôt calcaire : le tartre abîme les résistances de chauffe-eau et encrasse la robinetterie. On vous dit s'il faut détartrer, réparer ou remplacer."),
        ("Au sud et à l'est de Valence", "On couvre aussi tout le sud de l'agglomération et la plaine de Valence, jusqu'à la vallée de la Drôme. Pour les communes les plus éloignées (Crest, Livron, Loriol, Montélimar), on vous donne au téléphone une heure d'arrivée réaliste plutôt qu'une promesse qu'on ne tiendrait pas."),
      ],
      communes=[
        ("Portes-lès-Valence, Étoile-sur-Rhône, Beauvallon", "au sud de Valence, des résidences et des maisons des années 70 à 2000."),
        ("Saint-Marcel-lès-Valence, Montélier, Malissard, Chabeuil", "à l'est, entre Valence et le pied du Vercors, surtout des maisons individuelles."),
        ("Beaumont-lès-Valence, Montéléger, Montmeyran, Upie", "les villages du sud-est, à une vingtaine de minutes."),
        ("Livron-sur-Drôme, Loriol-sur-Drôme, Crest", "la basse vallée de la Drôme."),
        ("Montélimar", "plus au sud, avec une heure d'arrivée annoncée au téléphone selon les interventions en cours."),
      ],
      quartiers=["Centre-ville", "Fontbarlettes", "Le Plan", "Polygone", "Châteauvert", "Valensolles", "Les Baumes", "Laprat"],
      faq=[("Intervenez-vous partout à Valence ?", "Oui, dans tous les quartiers et dans les communes autour : Portes-lès-Valence, Saint-Marcel-lès-Valence, Bourg-lès-Valence, Chabeuil, Montélier, Étoile-sur-Rhône… L'heure d'arrivée vous est donnée au téléphone."),
           ("La fuite vient peut-être de l'appartement du dessus, que faire ?", "Coupez votre arrivée d'eau, prévenez le voisin et le syndic, mettez des bassines, et appelez-nous : on identifie l'origine et on vous remet un rapport pour l'assurance."),
           ("Mon chauffe-eau est plein de calcaire, faut-il le changer ?", "Pas toujours. Un détartrage avec le changement de l'anode ou de la résistance suffit parfois. Si la cuve fuit, il faut remplacer : on vous le dit après diagnostic."),
           ("Venez-vous jusqu'à Crest ou Montélimar ?", "Oui. Ces communes sont plus loin de nos bases : on vous donne au téléphone une heure d'arrivée réaliste.")],
      anciennes=["plombier-portes-les-valence", "plombier-saint-marcel-les-valence", "plombier-etoile-sur-rhone", "plombier-beaumont-les-valence",
                 "plombier-montelier", "plombier-chabeuil", "plombier-livron-sur-drome", "plombier-loriol-sur-drome", "plombier-crest", "plombier-montelimar"]),

 dict(slug="plombier-bourg-les-valence", ville="Bourg-lès-Valence", cp="26500", dep="Drôme",
      intro="Bourg-lès-Valence, juste au nord de Valence, est l'une des communes où nous intervenons le plus souvent et où nous arrivons le plus vite.",
      blocs=[
        ("Résidences et cités des années 60 à 80", "Entre les Chirouzes, le Valentin et les résidences proches du centre, beaucoup de logements datent des années 60 à 80. Les canalisations d'origine en acier ou en cuivre arrivent en fin de vie : fuites sur raccords, robinets d'arrêt grippés qu'on n'arrive plus à fermer, évacuations entartrées qui se bouchent. On remplace le tronçon abîmé plutôt que de colmater, avec un devis écrit avant."),
        ("Maisons des quartiers pavillonnaires", "Dans les maisons, les chauffe-eau électriques posés à la construction ont souvent dépassé quinze ou vingt ans. Quand le ballon fuit par le bas, la cuve est percée et il faut le remplacer. Quand il ne chauffe plus, c'est souvent la résistance ou le thermostat, qui se réparent. On vous dit franchement ce qui vaut le coup."),
        ("Le long du Rhône et de l'Isère", "Bourg-lès-Valence s'étend jusqu'au confluent de l'Isère et du Rhône. Vers Châteauneuf-sur-Isère et Pont-de-l'Isère, on intervient surtout dans des maisons avec jardin : regards extérieurs bouchés, canalisations enterrées, robinets extérieurs qui ont gelé. Pour une canalisation extérieure, on peut passer une caméra pour trouver l'origine exacte du problème."),
      ],
      communes=[
        ("Valence", "juste à côté, avec la même équipe et le même numéro."),
        ("Châteauneuf-sur-Isère, Pont-de-l'Isère", "au nord, le long de l'Isère."),
        ("Saint-Marcel-lès-Valence, Alixan", "à l'est, vers la gare Valence TGV."),
        ("Guilherand-Granges, Saint-Péray", "de l'autre côté du Rhône, côté Ardèche."),
      ],
      quartiers=["Centre", "Les Chirouzes", "Le Valentin", "Les Pêchers", "La Cité Chabeuil"],
      faq=[("Êtes-vous rapides à Bourg-lès-Valence ?", "Bourg-lès-Valence est collée à Valence : c'est l'une des communes où l'on arrive le plus vite. L'heure d'arrivée vous est donnée au téléphone."),
           ("Je n'arrive plus à fermer le robinet d'arrêt, que faire ?", "Coupez l'eau au compteur, au niveau du regard ou de la gaine technique. On remplace le robinet d'arrêt grippé, c'est une petite intervention."),
           ("Mon chauffe-eau fuit par le bas, peut-on le réparer ?", "Si l'eau vient de la cuve elle-même, non : elle est percée et il faut le remplacer. Si elle vient du groupe de sécurité ou d'un raccord, ça se répare."),
           ("Faites-vous aussi les salles de bain ?", "Oui : remplacement de baignoire par une douche et rénovation complète, avec visite et devis gratuits.")],
      anciennes=[]),

 dict(slug="plombier-romans-sur-isere", ville="Romans-sur-Isère", cp="26100", dep="Drôme",
      intro="Romans-sur-Isère et le pays de Romans font partie de notre secteur de tous les jours, à une vingtaine de minutes de Valence.",
      blocs=[
        ("Le centre historique de Romans", "Autour de la collégiale Saint-Barnard et dans les rues du vieux Romans, les maisons de ville et les immeubles anciens ont souvent des évacuations en fonte et des installations reprises plusieurs fois. Ce sont des canalisations qui se bouchent régulièrement, des fuites sur raccords et des descentes d'eaux usées fissurées. Quand un bouchon revient sans arrêt, on passe une caméra pour trouver la vraie cause au lieu de déboucher à l'aveugle."),
        ("Quartiers et lotissements", "À la Monnaie, aux Balmes, à Saint-Nicolas ou à la Presle, on intervient en appartement comme en maison : WC bouchés, chauffe-eau en panne, fuites sous évier, recherches de fuite quand le compteur tourne. Dans les lotissements autour, ce sont surtout des chauffe-eau électriques et des robinetteries à remplacer."),
        ("Bourg-de-Péage, de l'autre côté de l'Isère", "Bourg-de-Péage est couvert par la même équipe. Entre maisons de ville et lotissements, on y intervient pour les mêmes urgences : fuites, débouchages, chauffe-eau. Pour une fuite invisible, on cherche l'origine sans tout casser et on vous remet un rapport pour votre assurance habitation."),
        ("Les projets dans le pays de Romans", "On se déplace aussi pour les projets : remplacement de baignoire par une douche, rénovation de salle de bain, remplacement de chaudière gaz. Visite et devis gratuits, sans engagement."),
      ],
      communes=[
        ("Bourg-de-Péage", "juste en face, de l'autre côté de l'Isère."),
        ("Chatuzange-le-Goubet, Alixan, Saint-Paul-lès-Romans", "au sud et à l'ouest, surtout des maisons individuelles."),
        ("Mours-Saint-Eusèbe, Génissieux, Peyrins", "au nord de Romans."),
        ("Hostun, Saint-Jean-en-Royans", "vers le Vercors : l'heure d'arrivée réaliste vous est donnée au téléphone."),
      ],
      quartiers=["Centre historique", "La Monnaie", "Les Balmes", "Saint-Nicolas", "Les Chasses", "La Presle"],
      faq=[("Combien de temps pour venir à Romans ?", "En général le temps de trajet depuis Valence, une vingtaine de minutes, selon nos interventions en cours. L'heure exacte vous est donnée au téléphone."),
           ("Intervenez-vous à Bourg-de-Péage ?", "Oui, des deux côtés de l'Isère, ainsi qu'à Chatuzange-le-Goubet, Alixan, Saint-Paul-lès-Romans, Mours-Saint-Eusèbe, Génissieux et Peyrins."),
           ("Ma canalisation se rebouche sans arrêt, pourquoi ?", "Dans les maisons anciennes, c'est souvent un tuyau en fonte abîmé, une contre-pente ou des racines. Une inspection caméra permet de voir la cause et de réparer pour de bon."),
           ("Faites-vous les salles de bain à Romans ?", "Oui : remplacement de baignoire par une douche, rénovation complète, avec visite et devis gratuits.")],
      anciennes=["plombier-bourg-de-peage"]),

 dict(slug="plombier-guilherand-granges", ville="Guilherand-Granges", cp="07500", dep="Ardèche",
      intro="Guilherand-Granges, en face de Valence de l'autre côté du Rhône, est notre porte d'entrée côté Ardèche. On y intervient avec la même équipe et le même numéro que pour Valence.",
      blocs=[
        ("Une commune surtout résidentielle", "Guilherand-Granges, c'est surtout des maisons individuelles et de petites résidences. Les interventions les plus courantes : chauffe-eau qui ne chauffe plus, fuites sous évier ou derrière un WC, chasses d'eau qui coulent en continu, robinetteries à remplacer."),
        ("Les maisons à flanc de coteau", "Au pied du château de Crussol, vers Saint-Péray, Cornas ou Toulaud, beaucoup de maisons sont construites sur des terrains en pente. Les évacuations sont longues, avec des regards extérieurs, et elles se bouchent plus facilement. On fait le curage, et si ça revient, une inspection par caméra pour trouver la cause."),
        ("Plus loin en Ardèche", "On couvre aussi la vallée du Rhône côté Ardèche jusqu'à La Voulte-sur-Rhône, et Privas. Ces communes sont plus loin : on vous donne au téléphone une heure d'arrivée réaliste. À Privas, les hivers sont plus froids : canalisations gelées et chaudières gaz en panne y sont plus fréquentes."),
      ],
      communes=[
        ("Saint-Péray", "au pied de Crussol, juste à côté."),
        ("Cornas, Soyons, Toulaud, Châteaubourg", "les villages autour, entre vignes et coteaux."),
        ("Saint-Romain-de-Lerps, Alboussière", "sur les hauteurs."),
        ("La Voulte-sur-Rhône, Le Pouzin, Beauchastel, Saint-Laurent-du-Pape", "en descendant la vallée du Rhône."),
        ("Privas", "la préfecture de l'Ardèche, plus loin : heure d'arrivée annoncée au téléphone."),
      ],
      quartiers=["Centre", "Les Granges", "Crussol", "Le Pont"],
      faq=[("Venez-vous côté Ardèche ?", "Oui : Guilherand-Granges, Saint-Péray, Cornas, Soyons, Toulaud, Châteaubourg, et plus loin La Voulte-sur-Rhône et Privas."),
           ("Mon évacuation extérieure se bouche souvent, que faire ?", "On fait un curage du réseau, et si le problème revient, une inspection par caméra pour voir s'il y a une racine, une contre-pente ou un tuyau cassé."),
           ("Est-ce la même équipe qu'à Valence ?", "Oui, même équipe et même numéro des deux côtés du Rhône."),
           ("Le déplacement coûte-t-il plus cher pour Privas ?", "On travaille au prix juste : le déplacement est indiqué dans le devis avant l'intervention.")],
      anciennes=["plombier-saint-peray", "plombier-la-voulte-sur-rhone", "plombier-privas"]),

 dict(slug="plombier-tournon-sur-rhone", ville="Tournon-sur-Rhône", cp="07300", dep="Ardèche",
      intro="Tournon-sur-Rhône et ses environs, côté Ardèche face à Tain-l'Hermitage, font partie de notre zone d'intervention, entre Annonay et Valence.",
      blocs=[
        ("Le centre ancien de Tournon", "Entre le château, les quais et les rues étroites du centre, beaucoup de maisons de ville et de petits immeubles sont anciens. Les canalisations ont souvent été reprises plusieurs fois : fuites sur raccords, évacuations qui se bouchent, robinetterie à changer. Dans les immeubles, on vous aide à savoir si la fuite vient de chez vous ou des parties communes."),
        ("Les villages de la vallée du Doux et du vignoble", "De Mauves à Saint-Jean-de-Muzols et Lemps, on intervient surtout dans des maisons individuelles : chauffe-eau en panne, fuites, recherches de fuite quand le compteur tourne sans raison. Pour les maisons isolées, on vous donne au téléphone une heure d'arrivée réaliste."),
        ("Les projets", "On se déplace aussi pour une visite gratuite : rénovation de salle de bain, remplacement de baignoire par une douche, remplacement de chaudière gaz."),
      ],
      communes=[
        ("Tain-l'Hermitage", "de l'autre côté du Rhône, par la passerelle."),
        ("Mauves, Glun", "au sud, le long du Rhône."),
        ("Saint-Jean-de-Muzols, Lemps, Vion", "au nord et dans la vallée du Doux."),
        ("Plats, Saint-Barthélemy-le-Plain", "sur les hauteurs."),
      ],
      quartiers=["Centre-ville", "Quai Farconnet", "Les Luettes", "Saint-Antoine"],
      faq=[("Intervenez-vous à Tournon et à Tain ?", "Oui, des deux côtés du Rhône : Tournon-sur-Rhône, Tain-l'Hermitage, Mauves, Saint-Jean-de-Muzols, Glun, Vion…"),
           ("Le déplacement est-il plus cher pour Tournon ?", "On travaille au prix juste, déplacement compris dans le devis. Pas de surprise sur la facture."),
           ("La fuite vient peut-être des parties communes, que faire ?", "Coupez votre arrivée d'eau, prévenez le syndic ou le propriétaire, et appelez-nous : on identifie l'origine et on vous remet un rapport pour l'assurance.")],
      anciennes=[]),

 dict(slug="plombier-tain-l-hermitage", ville="Tain-l'Hermitage", cp="26600", dep="Drôme",
      intro="Tain-l'Hermitage et les villages du vignoble, côté Drôme, font partie de notre secteur entre Valence et le nord de la Drôme.",
      blocs=[
        ("Au pied de la colline de l'Hermitage", "Le centre de Tain, coincé entre le Rhône et la colline, compte beaucoup de maisons de ville anciennes. On y intervient pour les fuites sur canalisations anciennes, les évacuations bouchées et les chauffe-eau en panne."),
        ("Les villages du vignoble", "À Mercurol-Veaunes, Chanos-Curson, Crozes-Hermitage ou Érôme, ce sont surtout des maisons individuelles, parfois isolées. On vous donne au téléphone une heure d'arrivée réaliste plutôt qu'une promesse qu'on ne tiendrait pas."),
        ("Chaudières et chauffe-eau", "Chaudière gaz en panne ou trop ancienne ? On fait le diagnostic sur place et, si le remplacement est la bonne solution, un devis clair avec dépose de l'ancienne chaudière, pose et mise en service. Pour les chauffe-eau, l'eau calcaire de la vallée du Rhône use les résistances : on vous dit s'il faut détartrer, réparer ou remplacer."),
      ],
      communes=[
        ("Tournon-sur-Rhône", "en face, côté Ardèche."),
        ("Mercurol-Veaunes, Chanos-Curson, Crozes-Hermitage", "les villages du vignoble."),
        ("Érôme, Gervans, Serves-sur-Rhône", "au nord, le long du Rhône."),
        ("Pont-de-l'Isère, Beaumont-Monteux", "au sud, vers Valence."),
      ],
      quartiers=["Centre", "Les Rochas", "La Plaine", "Les Granges"],
      faq=[("Venez-vous dans les villages autour de Tain ?", "Oui : Mercurol-Veaunes, Chanos-Curson, Érôme, Crozes-Hermitage, Pont-de-l'Isère, Beaumont-Monteux… et Tournon de l'autre côté du Rhône."),
           ("Remplacez-vous les chaudières gaz à Tain ?", "Oui. Visite et devis gratuits, avec dépose de l'ancienne chaudière, pose et mise en service."),
           ("Mon chauffe-eau fait du bruit, est-ce grave ?", "Souvent c'est du calcaire accumulé au fond de la cuve. Un détartrage peut suffire, mais si la cuve fuit il faut le remplacer.")],
      anciennes=[]),

 dict(slug="plombier-saint-vallier", ville="Saint-Vallier", cp="26240", dep="Drôme",
      intro="Saint-Vallier, dans le nord de la Drôme, est à mi-chemin entre Annonay et Valence : en plein dans notre secteur.",
      blocs=[
        ("Saint-Vallier et la vallée de la Galaure", "Entre le centre de Saint-Vallier, au bord du Rhône, et les villages de la vallée de la Galaure, on intervient surtout en maison : fuites, WC bouchés, chauffe-eau qui ne chauffe plus, robinetterie à changer."),
        ("Les deux rives du Rhône", "Côté Ardèche, Sarras et Andance sont couverts par la même équipe. Depuis Annonay, Saint-Vallier est à une vingtaine de minutes : c'est une zone où l'on peut venir rapidement."),
        ("Le nord de la Drôme", "Plus au nord, Saint-Rambert-d'Albon, Anneyron et Albon font aussi partie de notre secteur, ainsi que Chanas côté Isère. Pour une fuite invisible, on cherche l'origine sans tout casser et on vous remet un rapport pour l'assurance."),
      ],
      communes=[
        ("Ponsas, Laveyron, Saint-Uze", "autour de Saint-Vallier."),
        ("Sarras, Andance", "en face, côté Ardèche."),
        ("Saint-Rambert-d'Albon, Albon, Anneyron, Andancette, Beausemblant", "au nord de la Drôme."),
        ("Chanas", "côté Isère."),
        ("Hauterives, Châteauneuf-de-Galaure", "dans la vallée de la Galaure."),
      ],
      quartiers=[],
      faq=[("Venez-vous à Saint-Vallier et Sarras ?", "Oui, des deux côtés du Rhône : Saint-Vallier, Ponsas, Laveyron, Saint-Uze, Sarras, Andance…"),
           ("Êtes-vous loin de Saint-Vallier ?", "Non, nous sommes implantés à Annonay, à une vingtaine de minutes."),
           ("Intervenez-vous à Saint-Rambert-d'Albon ?", "Oui, ainsi qu'à Albon, Anneyron, Andancette, Beausemblant et Chanas.")],
      anciennes=["plombier-saint-rambert-d-albon"]),

 dict(slug="plombier-grenoble", ville="Grenoble", cp="38000", dep="Isère",
      intro="Nous intervenons à Grenoble et dans toute l'agglomération grenobloise, en appartement comme en maison, pour les urgences comme pour les projets.",
      blocs=[
        ("Les immeubles du centre", "Dans le centre, à l'Île Verte, à Championnet ou autour de Berriat, beaucoup d'immeubles sont anciens et en copropriété. Les colonnes et les évacuations sont communes : une fuite peut vite descendre chez le voisin du dessous. On coupe, on trouve l'origine, on vous dit si ça vient de chez vous ou des parties communes, et on remet un rapport pour le syndic et l'assurance."),
        ("Les hivers et le chauffage", "Les hivers grenoblois sont froids. Les canalisations qui passent dans une cave, un garage ou une façade exposée peuvent geler, et les chaudières gaz tournent beaucoup : les pannes arrivent souvent en plein froid. On dépanne, et si votre chaudière est en fin de vie, on vous fait un devis de remplacement clair."),
        ("L'agglomération, d'Échirolles à Meylan", "D'Échirolles à Saint-Martin-d'Hères, de Fontaine à Meylan, on intervient pour les mêmes urgences : WC bouchés, fuites sous évier, chauffe-eau qui ne chauffe plus, recherches de fuite quand le compteur tourne. Pour les bailleurs et les agences, on envoie la facture détaillée et le compte rendu."),
        ("Le pays voironnais", "On couvre aussi Voiron, Moirans, Coublevie et Saint-Jean-de-Moirans. Ces communes sont plus loin : l'heure d'arrivée réaliste vous est donnée au téléphone."),
      ],
      communes=[
        ("Échirolles, Le Pont-de-Claix, Eybens", "au sud de Grenoble, grands ensembles et maisons."),
        ("Saint-Martin-d'Hères, Gières, Poisat", "à l'est, autour du campus."),
        ("Meylan, La Tronche, Montbonnot", "au nord-est."),
        ("Fontaine, Seyssinet-Pariset, Seyssins, Sassenage", "à l'ouest, au pied du Vercors."),
        ("Saint-Égrève, Le Fontanil-Cornillon, Saint-Martin-le-Vinoux", "au nord-ouest."),
        ("Voiron, Moirans, Coublevie, Saint-Jean-de-Moirans, Voreppe", "le pays voironnais."),
        ("Claix, Varces, Vif", "au sud de l'agglomération."),
      ],
      quartiers=["Centre-ville", "Championnet", "Île Verte", "Saint-Bruno", "Les Eaux-Claires", "Villeneuve", "Europole", "Berriat"],
      faq=[("Intervenez-vous dans toute l'agglomération grenobloise ?", "Oui : Grenoble, Échirolles, Saint-Martin-d'Hères, Fontaine, Seyssinet-Pariset, Saint-Égrève, Meylan, Eybens, Sassenage, Le Pont-de-Claix… et le pays voironnais. L'heure d'arrivée vous est donnée au téléphone."),
           ("Pouvez-vous fournir un rapport pour le syndic ou l'assurance ?", "Oui. En cas de dégât des eaux en copropriété, on vous remet un rapport d'intervention et une facture détaillée pour votre assurance et votre syndic."),
           ("Ma chaudière est tombée en panne en plein hiver, que faire ?", "Notez la marque et le code erreur affiché, vérifiez que le gaz et l'électricité arrivent bien, et appelez-nous : on vous dit au téléphone si c'est urgent et quand on peut venir."),
           ("Venez-vous à Voiron ?", "Oui, ainsi qu'à Moirans, Coublevie, Saint-Jean-de-Moirans et Voreppe. L'heure d'arrivée vous est donnée au téléphone.")],
      anciennes=["plombier-echirolles", "plombier-saint-martin-d-heres", "plombier-fontaine", "plombier-meylan", "plombier-saint-egreve",
                 "plombier-seyssinet-pariset", "plombier-eybens", "plombier-sassenage", "plombier-le-pont-de-claix", "plombier-voiron", "plombier-moirans"]),

 dict(slug="plombier-vienne", ville="Vienne", cp="38200", dep="Isère",
      intro="Vienne et le pays viennois, au bord du Rhône, font partie de notre zone d'intervention en Isère.",
      blocs=[
        ("Le centre historique", "Autour de la cathédrale Saint-Maurice et du théâtre antique, beaucoup d'immeubles sont anciens : colonnes d'eau, évacuations en fonte et raccords fatigués sont à l'origine de nombreuses fuites et canalisations bouchées. En copropriété, on vous aide à savoir si la fuite vient de chez vous ou des parties communes, et on remet un rapport pour le syndic et l'assurance."),
        ("Quartiers résidentiels et vallée de la Gère", "À Estressin, Malissol ou Saint-Germain, et en remontant la vallée de la Gère vers Pont-Évêque et Estrablin, on intervient surtout pour des chauffe-eau en panne, des WC qui fuient et des recherches de fuite quand le compteur tourne."),
        ("Le sud du pays viennois", "Plus au sud, Saint-Maurice-l'Exil et Le Péage-de-Roussillon sont aussi couverts. L'heure d'arrivée réaliste vous est toujours donnée au téléphone."),
      ],
      communes=[
        ("Pont-Évêque, Estrablin", "dans la vallée de la Gère."),
        ("Seyssuel, Chuzelles, Villette-de-Vienne", "au nord de Vienne."),
        ("Jardin, Septème", "à l'est."),
        ("Saint-Maurice-l'Exil, Le Péage-de-Roussillon", "au sud, vers l'Isère rhodanienne."),
      ],
      quartiers=["Centre historique", "Estressin", "Malissol", "Saint-Germain", "L'Isle", "Pipet", "Charlemagne"],
      faq=[("Intervenez-vous à Vienne et dans le pays viennois ?", "Oui : Vienne, Pont-Évêque, Estrablin, Seyssuel, Jardin, Chuzelles, Villette-de-Vienne, Septème… et plus au sud Saint-Maurice-l'Exil et Le Péage-de-Roussillon."),
           ("Pouvez-vous intervenir dans un immeuble ancien du centre ?", "Oui. On localise l'origine de la fuite ou du bouchon, on répare, et on fournit le rapport pour le syndic et l'assurance en cas de dégât des eaux."),
           ("Mon WC fuit en continu, est-ce urgent ?", "Pas dangereux, mais ça peut coûter cher sur la facture d'eau. Fermez le robinet d'arrêt du WC en attendant : c'est souvent un mécanisme de chasse à changer.")],
      anciennes=[]),
]

# Ancienne page -> page qui la remplace
REDIRECTIONS = {old: v["slug"] for v in VILLES for old in v["anciennes"]}


def page(v):
    s = BASE
    V, CP = v["ville"], v["cp"]
    url = f"https://reseauartisansfrance.com/{v['slug']}/"
    noms = [c for groupe, _ in v["communes"] for c in groupe.split(", ")]
    title = f"Plombier à {V} ({CP}) : urgence, fuite, WC bouché, chauffe-eau | Réseau Artisans France"
    desc = f"Plombier à {V} et alentours ({', '.join(noms[:3])}…) : fuite d'eau, WC bouché, chauffe-eau en panne, chaudière gaz. Devis écrit avant les travaux, au prix juste."
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", s, flags=re.S)
    s = s.replace('<meta name="facebook-domain-verification" content="zgn82bjjiiikyrotvltoshbax3lbhl" />\n', "")
    # Chemins relatifs : la page est dans un sous-dossier
    s = re.sub(r'(href|src)="assets/', r'\1="../assets/', s)
    s = s.replace('href="mentions-legales.html"', 'href="../mentions-legales.html"').replace('href="confidentialite.html"', 'href="../confidentialite.html"')
    s = s.replace("Urgence plomberie · Drôme-Ardèche", f"Plombier à {V} · {CP}", 1)
    s = s.replace("<span>Votre plombier,</span>", f"<span>Votre plombier à {V},</span>", 1)
    s = s.replace("<span data-ville>Valence</span>", f"<span data-ville>{V}</span>")
    # Contenu générique retiré des pages ville (déjà sur l'accueil) : moins de texte en double
    s = re.sub(r'<!-- EN ATTENDANT -->\s*<section id="reflexes">.*?</section>\s*', '', s, count=1, flags=re.S)
    # Bloc zones : communes propres à la ville
    zones = re.search(r'(<section class="alt" id="zones">.*?</section>)', s, re.S).group(1)
    new_zones = f'''<section class="alt" id="zones">
    <div class="wrap">
      <h2>Les communes que nous couvrons autour de {V}</h2>
      <ul>{"".join(f"<li><b>{g}</b> : {t}</li>" for g, t in v["communes"])}</ul>
      <div class="chips">{"".join(f'<span class="chip"><svg class="ic"><use href="#i-pin"/></svg>{x}</span>' for x in [V] + noms)}</div>
      <p class="legal">Votre commune n'est pas dans la liste ? Appelez-nous, on vous dit tout de suite si on peut venir.</p>
    </div>
  </section>'''
    s = s.replace(zones, new_zones, 1)
    # Bloc local inséré avant les urgences
    bref = (f"<p class=\"bref\"><b>En bref :</b> Réseau Artisans France est une entreprise de plomberie et de chauffage "
            f"implantée à Annonay, qui intervient à {V} ({CP}) et autour ({', '.join(noms[:4])}…) : fuite d'eau, WC et canalisations bouchés, "
            f"chauffe-eau en panne, dépannage et remplacement de chaudière gaz, rénovation de salle de bain. "
            f"Devis écrit gratuit avant les travaux, paiement après l'intervention, au prix juste. "
            f"Téléphone : 06 23 83 20 29.</p>")
    autres = " · ".join(f'<a href="../{x["slug"]}/">Plombier à {x["ville"]}</a>' for x in VILLES if x is not v)
    local = f'''<section id="local">
    <div class="wrap">
      <h2>Votre plombier à {V}</h2>
      {bref}
      <p class="sub">{v["intro"]}</p>
      {"".join(f"<h3>{t}</h3><p>{p}</p>" for t, p in v["blocs"])}
      {("<p><b>Quartiers où nous intervenons :</b> " + ", ".join(v["quartiers"]) + ".</p>") if v.get("quartiers") else ""}
      <p>Urgences : <a href="../fuite-d-eau/">fuite d'eau</a> · <a href="../debouchage/">WC et canalisations bouchés</a> · <a href="../chauffe-eau-en-panne/">chauffe-eau en panne</a> · <a href="../depannage-chaudiere/">chaudière en panne</a>.</p>
      <p>Pour un projet : <a href="../salle-de-bain/">rénovation de salle de bain</a> · <a href="../chaudiere/">remplacement de chaudière gaz</a> · <a href="../chauffe-eau/">remplacement de chauffe-eau</a>.</p>
      <p>Nos autres villes : {autres}.</p>
    </div>
  </section>
  '''
    s = s.replace('<section class="alt" id="urgences">', local + '<section class="alt" id="urgences">', 1)
    # FAQ : les questions locales d'abord, puis seulement 2 questions générales (prix, paiement)
    faq_sec = re.search(r'<section id="faq">.*?</section>', s, re.S).group(0)
    garder = [d for d in re.findall(r"<details>.*?</details>", faq_sec, re.S) if "Combien coûte" in d or "Comment je paie" in d]
    local_faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in v["faq"])
    new_faq = re.sub(r"<details>.*</details>", lambda m: local_faq + "\n      " + "\n      ".join(garder), faq_sec, count=1, flags=re.S)
    s = s.replace(faq_sec, new_faq, 1)
    # Données structurées
    ld = {"@context": "https://schema.org", "@type": "Plumber", "name": "Réseau Artisans France", "url": url,
          "telephone": TEL, "image": "https://reseauartisansfrance.com/assets/raf-logo.png",
          "address": {"@type": "PostalAddress", "streetAddress": "60 rue des Bouvreuils", "postalCode": "07100", "addressLocality": "Annonay", "addressCountry": "FR"},
          "areaServed": [{"@type": "City", "name": x} for x in [V] + noms],
          "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}}
    s = s.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>', 1)
    return seo.enrich(s, url, [(f"Plombier à {V}", url)])


if __name__ == "__main__":
    for v in VILLES:
        d = os.path.join(HERE, v["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(v))
        print(v["slug"])
