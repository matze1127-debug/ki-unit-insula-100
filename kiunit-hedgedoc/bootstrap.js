const models = require('/hedgedoc/lib/models/');
const email = process.env.KIUNIT_OWNER_EMAIL;
const password = process.env.KIUNIT_OWNER_PASSWORD;
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
(async () => {
  if (!email || !password) throw new Error('Missing first-account configuration');
  const deadline = Date.now() + 1200000;
  let existing;
  while (true) {
    try {
      existing = await models.User.findOne({where: {email, profileProvider: 'email'}});
      break;
    } catch (error) {
      if (Date.now() >= deadline) throw new Error('Database or migrations did not become ready');
      await delay(3000);
    }
  }
  if (existing) {
    console.log('Existing HedgeDoc account preserved');
  } else {
    await models.User.create({email, password, profileProvider: 'email'});
    console.log('First HedgeDoc account created with the generated credential');
  }
  await models.sequelize.close();
})().catch(error => { console.error('First-account bootstrap failed: ' + error.name); process.exit(1); });
