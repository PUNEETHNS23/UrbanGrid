const mongoose = require('mongoose')
require('colors')

// Suppress strictQuery warnings
mongoose.set('strictQuery', true)

// Singleton: store connections so DB connects only once
let dbConnections = null

const connectDBs = async () => {
  if (dbConnections) return dbConnections

  try {
    const usersDB = await mongoose.createConnection(process.env.USERS_DB_URI)
    const propertiesDB = await mongoose.createConnection(
      process.env.PROPERTIES_DB_URI
    )
    const demandsDB = await mongoose.createConnection(
      process.env.DEMANDS_DB_URI
    )
    const ratingDB = await mongoose.createConnection(process.env.RATING_DB_URI)

    console.log('✅ All Databases Connected...'.green)
    dbConnections = { usersDB, propertiesDB, demandsDB, ratingDB }
    return dbConnections
  } catch (err) {
    console.error('❌ DB Connection Error:', err.message)
    process.exit(1)
  }
}

module.exports = connectDBs