import './App.css'

function App() {
  return (
    <div className="dashboard">
      <header>
        <h1>CryptoBOM-Guard</h1>
        <p>Automated Cryptographic Inventory & Crypto-Agility Engine</p>
      </header>

      <h2>Security Dashboard</h2>

      <div className="cards">
        <div className="card">
          <h3>RSA</h3>
          <p className="high">HIGH RISK</p>
        </div>

        <div className="card">
          <h3>ECC</h3>
          <p className="medium">MEDIUM RISK</p>
        </div>

        <div className="card">
          <h3>AES</h3>
          <p className="low">LOW RISK</p>
        </div>
      </div>

      <h2>Cryptographic Inventory</h2>

      <table>
        <thead>
          <tr>
            <th>Algorithm</th>
            <th>Category</th>
            <th>Risk Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>RSA</td>
            <td>Asymmetric</td>
            <td className="high">HIGH</td>
          </tr>
          <tr>
            <td>ECC</td>
            <td>Asymmetric</td>
            <td className="medium">MEDIUM</td>
          </tr>
          <tr>
            <td>AES</td>
            <td>Symmetric</td>
            <td className="low">LOW</td>
          </tr>
        </tbody>
      </table>

      <footer>
        CryptoBOM-Guard | Cyber Security Project
      </footer>
    </div>
  )
}

export default App