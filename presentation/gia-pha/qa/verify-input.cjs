/* Compatibility command for the current consolidated deck. */
require('./verify-consolidated.cjs').run().catch(e=>{console.error(e);process.exitCode=1});
