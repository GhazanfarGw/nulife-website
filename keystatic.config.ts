import { config, fields, collection, singleton } from '@keystatic/core';

// Content is stored as JSON/Markdoc files in this repo.
// Locally the CMS edits files on disk; on Vercel it commits to GitHub (see README).
const storage =
  import.meta.env.PUBLIC_KEYSTATIC_REPO
    ? ({ kind: 'github', repo: import.meta.env.PUBLIC_KEYSTATIC_REPO } as const)
    : ({ kind: 'local' } as const);

const img = (label: string, description?: string) =>
  fields.image({ label, description, directory: 'public/img', publicPath: '/img/' });

const link = (label: string, description?: string) => fields.text({ label, description });

const seo = fields.object(
  {
    title: fields.text({ label: 'SEO title (browser tab and Google)' }),
    description: fields.text({ label: 'Meta description', multiline: true }),
    jsonld: fields.text({ label: 'Structured data (JSON-LD, advanced)', multiline: true }),
  },
  { label: 'SEO' }
);

const pill = fields.object({ label: fields.text({ label: 'Button text' }), url: link('Button link') }, { label: 'Button' });

export default config({
  storage,
  ui: {
    brand: { name: 'NuLife website' },
    navigation: {
      'Site-wide': ['site', 'home', 'pricing', 'schedule'],
      'Programs & people': ['programs', 'coaches', 'stories', 'challenges', 'events'],
      Shop: ['products'],
      'News & pages': ['posts', 'pages', 'faqs'],
      SEO: ['seo'],
    },
  },
  singletons: {
    site: singleton({
      label: 'Site settings',
      path: 'src/content/site',
      format: { data: 'json' },
      schema: {
        phone: fields.text({ label: 'Phone (display)' }),
        phoneHref: fields.text({ label: 'Phone (tel: link, digits)' }),
        email: fields.text({ label: 'Email' }),
        address1: fields.text({ label: 'Address line 1' }),
        address2: fields.text({ label: 'Address line 2' }),
        mapsUrl: link('Google Maps link'),
        hours: fields.text({ label: 'Staffed hours', multiline: true }),
        instagram: link('Instagram'),
        facebook: link('Facebook'),
        youtube: link('YouTube'),
        promo: fields.object(
          {
            enabled: fields.checkbox({ label: 'Show promo strip' }),
            text: fields.text({ label: 'Text' }),
            linkLabel: fields.text({ label: 'Link text' }),
            url: link('Link'),
          },
          { label: 'Promo strip (top banner)' }
        ),
        firstClass: fields.text({ label: 'Try-a-class line', multiline: true }),
        memberLogin: link('Member login link (Wix)', 'Members area login on the Wix site'),
        gymLogin: link('Gym portal login (GymMaster)'),
        cta: fields.object(
          { heading: fields.text({ label: 'Heading' }), text: fields.text({ label: 'Text', multiline: true }), button: pill },
          { label: 'Call-to-action banner (shown on most pages)' }
        ),
      },
    }),
    home: singleton({
      label: 'Homepage',
      path: 'src/content/home',
      format: { data: 'json' },
      schema: {
        heroLines: fields.array(fields.text({ label: 'Line' }), { label: 'Hero headline lines (last word of last line is purple)', itemLabel: (p) => p.value }),
        heroNote: fields.text({ label: 'Hero note (next to coach photos)', multiline: true }),
        heroImage: img('Hero background image'),
        heroVideo: fields.text({ label: 'Hero video URL (.mp4, optional)', description: 'Leave empty to show the image only.' }),
        heroAvatars: fields.array(img('Avatar'), { label: 'Coach avatars in hero' }),
        heroButton: pill,
        heroLink: pill,
        badge: fields.object({ show: fields.checkbox({ label: 'Show rating badge' }), rating: fields.text({ label: 'Rating' }), text: fields.text({ label: 'Text' }) }, { label: 'Rating badge' }),
        intro: fields.text({ label: 'Big intro statement', multiline: true }),
        introBody: fields.text({ label: 'Intro paragraph', multiline: true }),
        introImages: fields.array(img('Image'), { label: 'Intro images (2)' }),
        stats: fields.array(fields.object({ value: fields.text({ label: 'Value' }), label: fields.text({ label: 'Label' }) }), { label: 'Stats band', itemLabel: (p) => `${p.fields.value.value} ${p.fields.label.value}` }),
        definition: fields.text({ label: 'NuLife definition', multiline: true }),
        lookVideo: fields.text({ label: '"A look inside" video URL (.mp4, optional)' }),
        lookPoster: img('"A look inside" poster image'),
        discoverImages: fields.array(img('Image'), { label: '"Discover Strength" rotating images' }),
        social: fields.array(fields.object({ image: img('Image'), url: link('Link'), alt: fields.text({ label: 'Alt text' }) }), { label: 'Social tiles', itemLabel: (p) => p.fields.alt.value }),
        results: fields.array(fields.object({ image: img('Image'), caption: fields.text({ label: 'Caption' }) }), { label: 'Results gallery', itemLabel: (p) => p.fields.caption.value }),
      },
    }),
    pricing: singleton({
      label: 'Pricing',
      path: 'src/content/pricing',
      format: { data: 'json' },
      schema: {
        heading: fields.text({ label: 'Heading' }),
        tabs: fields.array(
          fields.object({
            label: fields.text({ label: 'Tab name' }),
            plans: fields.array(
              fields.object({
                name: fields.text({ label: 'Plan name' }),
                price: fields.text({ label: 'Price', description: 'e.g. $70' }),
                unit: fields.text({ label: 'Unit', description: 'e.g. /mo' }),
                memberPrice: fields.text({ label: 'Member price (optional)', description: 'e.g. $39 — shown as "NuLife members: $39/mo"' }),
                badge: fields.text({ label: 'Badge (optional)' }),
                features: fields.array(fields.text({ label: 'Feature' }), { label: 'Features', itemLabel: (p) => p.value }),
                note: fields.text({ label: 'Small print' }),
                ctaLabel: fields.text({ label: 'Button text' }),
                ctaUrl: link('Button link', 'GymMaster or Wix link'),
              }),
              { label: 'Plans', itemLabel: (p) => `${p.fields.name.value} ${p.fields.price.value}` }
            ),
          }),
          { label: 'Tabs', itemLabel: (p) => p.fields.label.value }
        ),
        footnotes: fields.array(fields.text({ label: 'Line' }), { label: 'Footnotes', itemLabel: (p) => p.value }),
      },
    }),
    schedule: singleton({
      label: 'Schedule page',
      path: 'src/content/schedule',
      format: { data: 'json' },
      schema: {
        intro: fields.text({ label: 'Intro', multiline: true }),
        calendarUrl: link('GymMaster class calendar URL'),
        bookUrl: link('Book-online button link'),
      },
    }),
  },
  collections: {
    programs: collection({
      label: 'Programs',
      path: 'src/content/programs/*',
      slugField: 'title',
      format: { data: 'json' },
      schema: {
        title: fields.slug({ name: { label: 'Title' }, slug: { label: 'Page URL', description: 'Keep the existing URL (e.g. bootcamp-classes-cleveland) to protect Google rankings.' } }),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
        cardImage: img('Card / header image'),
        sideImage: img('Side image'),
        short: fields.text({ label: 'Short line', multiline: true }),
        headline: fields.text({ label: 'Page headline' }),
        intro: fields.array(fields.text({ label: 'Paragraph', multiline: true }), { label: 'Intro paragraphs' }),
        highlights: fields.array(fields.text({ label: 'Item' }), { label: 'Highlights (ticks)', itemLabel: (p) => p.value }),
        forTitle: fields.text({ label: 'List title' }),
        forList: fields.array(fields.text({ label: 'Item' }), { label: 'List', itemLabel: (p) => p.value }),
        whatTitle: fields.text({ label: 'Second block title' }),
        whatText: fields.text({ label: 'Second block text', multiline: true }),
        priceNote: fields.text({ label: 'Pricing note', multiline: true }),
        classes: fields.array(fields.text({ label: 'Class' }), { label: 'Related classes', itemLabel: (p) => p.value }),
        cta: pill,
        seo,
      },
    }),
    coaches: collection({
      label: 'Coaches',
      path: 'src/content/coaches/*',
      slugField: 'name',
      format: { data: 'json' },
      schema: {
        name: fields.slug({ name: { label: 'Name' } }),
        role: fields.text({ label: 'Role' }),
        photo: img('Photo'),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
        personalTraining: fields.checkbox({ label: 'Offers personal training' }),
        ptNote: fields.text({ label: 'Personal training note' }),
        link: link('Link (optional)'),
      },
    }),
    stories: collection({
      label: 'Success stories',
      path: 'src/content/stories/*',
      slugField: 'name',
      format: { data: 'json' },
      schema: {
        name: fields.slug({ name: { label: 'Name' } }),
        quote: fields.text({ label: 'Quote', multiline: true }),
        source: fields.text({ label: 'Source' }),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
      },
    }),
    challenges: collection({
      label: 'Challenges',
      path: 'src/content/challenges/*',
      slugField: 'title',
      format: { data: 'json' },
      schema: {
        title: fields.slug({ name: { label: 'Title' } }),
        status: fields.select({ label: 'Status', options: [{ label: 'Open now', value: 'open' }, { label: 'Past', value: 'past' }], defaultValue: 'past' }),
        when: fields.text({ label: 'Dates' }),
        text: fields.text({ label: 'Description', multiline: true }),
        image: img('Flyer image'),
        registerUrl: link('Registration link'),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
      },
    }),
    events: collection({
      label: 'Events',
      path: 'src/content/events/*',
      slugField: 'title',
      format: { data: 'json' },
      schema: {
        title: fields.slug({ name: { label: 'Title' } }),
        when: fields.text({ label: 'Date' }),
        upcoming: fields.checkbox({ label: 'Upcoming' }),
        text: fields.text({ label: 'Description', multiline: true }),
        image: img('Image'),
        url: link('Tickets / RSVP link'),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
      },
    }),
    products: collection({
      label: 'Shop highlights',
      path: 'src/content/products/*',
      slugField: 'name',
      format: { data: 'json' },
      schema: {
        name: fields.slug({ name: { label: 'Product name' } }),
        image: img('Image'),
        regular: fields.text({ label: 'Regular price (optional, shown struck through)' }),
        price: fields.text({ label: 'Price' }),
        wixPath: fields.text({ label: 'Wix product path', description: 'e.g. /product-page/nulife-rally-towel' }),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
      },
    }),
    faqs: collection({
      label: 'FAQ',
      path: 'src/content/faqs/*',
      slugField: 'question',
      format: { data: 'json' },
      schema: {
        question: fields.slug({ name: { label: 'Question' } }),
        answer: fields.text({ label: 'Answer', multiline: true }),
        order: fields.integer({ label: 'Order', defaultValue: 1 }),
      },
    }),
    posts: collection({
      label: 'Blog & news',
      path: 'src/content/posts/*',
      slugField: 'title',
      format: { contentField: 'content' },
      entryLayout: 'content',
      schema: {
        title: fields.slug({ name: { label: 'Title' } }),
        date: fields.date({ label: 'Date', defaultValue: { kind: 'today' } }),
        cover: img('Cover image'),
        excerpt: fields.text({ label: 'Excerpt', multiline: true }),
        content: fields.markdoc({ label: 'Content' }),
        seo,
      },
    }),
    pages: collection({
      label: 'Pages & campaigns',
      path: 'src/content/pages/*',
      slugField: 'title',
      format: { contentField: 'content' },
      entryLayout: 'content',
      schema: {
        title: fields.slug({ name: { label: 'Title' }, slug: { label: 'Page URL', description: 'Becomes nulifefitnesscamp.com/<url>' } }),
        crumb: fields.text({ label: 'Small label above title' }),
        heroImage: img('Header image'),
        intro: fields.text({ label: 'Intro', multiline: true }),
        buttons: fields.array(pill, { label: 'Buttons', itemLabel: (p) => p.fields.label.value }),
        content: fields.markdoc({ label: 'Content' }),
        showCta: fields.checkbox({ label: 'Show call-to-action banner', defaultValue: true }),
        seo,
      },
    }),
    seo: collection({
      label: 'SEO for fixed pages',
      path: 'src/content/seo/*',
      slugField: 'page',
      format: { data: 'json' },
      schema: {
        page: fields.slug({ name: { label: 'Page (path)' } }),
        title: fields.text({ label: 'SEO title' }),
        description: fields.text({ label: 'Meta description', multiline: true }),
        jsonld: fields.text({ label: 'Structured data (JSON-LD)', multiline: true }),
      },
    }),
  },
});
