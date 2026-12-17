// Configuration for the Code Quality Challenge.
//
// This file ships inside the SCORM package, so anything in it is readable by
// students. It must therefore never contain credentials. The generator script on
// the university server holds whatever it needs itself and is only reachable
// from within the university network.
window.APP_CONFIG = {
    // Script on the university server that prompts the LLM and returns a challenge.
    generatorUrl: "https://projex.napier.ac.uk/util/generate-code-example",

    // The one request parameter the script needs, and the range it accepts.
    difficulty: { param: "difficulty", min: 1, max: 5 },

    // How long to wait for the LLM before giving up (milliseconds).
    timeoutMs: 60000
};
