import React, { useState } from "react";
import axios from "axios";
import { Container, Button, Table, Form, Spinner } from "react-bootstrap";
import 'bootstrap/dist/css/bootstrap.min.css';

function App() {
  const [file, setFile] = useState(null);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a file!");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);
      const res = await axios.post("http://127.0.0.1:8000/parse-omr/", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      // Set multiple roll results
      setResults(res.data.results || []);
    } catch (error) {
      console.error(error);
      alert("Error uploading or parsing file.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container className="mt-5">
      <h2>OMR Sheet Parser</h2>

      <Form.Group controlId="formFile" className="mb-3">
        <Form.Label>Upload OMR Sheet (PDF/Image)</Form.Label>
        <Form.Control
          type="file"
          accept=".pdf,image/*"
          onChange={handleFileChange}
        />
      </Form.Group>

      <Button
        onClick={handleUpload}
        disabled={!file || loading}
      >
        {loading ? <Spinner animation="border" size="sm" /> : "Upload"}
      </Button>

      {results.length > 0 && (
        <div className="mt-4">
          {results.map((item, index) => (
            <div key={index} className="mb-5">
              <h4>Roll Number: {item.roll_number}</h4>
              <Table striped bordered hover>
                <thead>
                  <tr>
                    <th>Question</th>
                    <th>Answer</th>
                  </tr>
                </thead>
                <tbody>
                  {item.answers.map((ans, idx) => (
                    <tr key={idx}>
                      <td>{ans.question}</td>
                      <td>{ans.answer}</td>
                    </tr>
                  ))}
                </tbody>
              </Table>
            </div>
          ))}
        </div>
      )}
    </Container>
  );
}

export default App;
