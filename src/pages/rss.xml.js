// Feed RSS de todos los artículos, del más reciente al más antiguo.
//
// Solo lleva título, fecha y la `description` del frontmatter, nunca el cuerpo:
// el lector tiene que venir a la página, que es donde están la metodología, el
// aviso de afiliado y el enlace con tag. Un feed con el cuerpo entero repartiría
// enlaces de afiliado fuera del sitio sin ese contexto.
import rss from "@astrojs/rss";
import { getCollection } from "astro:content";
import { SITE } from "../config/site";

export async function GET(context) {
  const posts = (await getCollection("blog")).sort(
    (a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf()
  );

  return rss({
    title: SITE.name,
    description:
      "Guías de compra con criterio de ingeniero: la física de los instrumentos de medida y qué dicen —y qué callan— sus fichas técnicas.",
    site: context.site,
    items: posts.map((post) => ({
      title: post.data.title,
      pubDate: post.data.pubDate,
      description: post.data.description,
      link: `/blog/${post.id}/`,
      categories: [post.data.category],
    })),
    customData: "<language>es-es</language>",
    trailingSlash: true,
  });
}
