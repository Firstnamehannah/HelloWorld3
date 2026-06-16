/*
A KBase module: keenholdhcHelloWorld3
*/

module keenholdhcHelloWorld3 {
    typedef structure {
        string report_name;
        string report_ref;
    } ReportResults;

    /*
        This example function accepts any number of parameters and returns results in a KBaseReport
    */
    funcdef run_keenholdhcHelloWorld3(mapping<string,UnspecifiedObject> params) returns (ReportResults output) authentication required;

};
